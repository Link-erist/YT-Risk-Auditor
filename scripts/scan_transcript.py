"""Scan a YouTube transcript and preserve TXT line or SRT cue locations."""

import argparse
from bisect import bisect_right
from dataclasses import dataclass
import hashlib
from html import unescape
import json
from pathlib import Path
import re
import sys


TIMECODE = r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}"
TIMING = re.compile(rf"({TIMECODE})\s*-->\s*({TIMECODE})(?:\s+.*)?")
CAPTION_TAG = re.compile(r"</?(?:b|i|u|s|font)(?:\s+[^>]*)?>|\{\\[^{}]*\}", re.I)


@dataclass
class CaptionLine:
    number: int
    text: str
    cue: int | None = None
    start: str | None = None
    end: str | None = None
    section: int = 0


def decode_text(raw):
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")
    return raw.decode("utf-8-sig")


def milliseconds(timecode):
    hour, minute, second, fraction = map(int, re.split("[:,]", timecode))
    return ((hour * 60 + minute) * 60 + second) * 1000 + fraction


def srt_lines(lines):
    blocks = []
    block = []
    for number, line in enumerate(lines, 1):
        if line.strip():
            block.append((number, line))
        elif block:
            blocks.append(block)
            block = []
    if block:
        blocks.append(block)

    rows, issues, cue_count = [], [], 0
    section = 0
    for block in blocks:
        timing = TIMING.fullmatch(block[1][1].strip()) if len(block) >= 3 else None
        if (
            timing is None
            or not re.fullmatch(r"[0-9]+", block[0][1].strip())
            or milliseconds(timing[2]) < milliseconds(timing[1])
        ):
            issues.append(f"Could not parse SRT block at physical line {block[0][0]}.")
            section += 1
            continue
        cue = int(block[0][1])
        cue_count += 1
        for number, line in block[2:]:
            cleaned = unescape(CAPTION_TAG.sub("", line))
            rows.append(CaptionLine(number, cleaned, cue, *timing.groups(), section))

    if not rows:
        issues.append("No SRT caption text was parsed.")
    return rows, issues, cue_count


def compile_watchlist(raw):
    rules = {}
    for line in decode_text(raw).splitlines():
        rule = " ".join(line.split())
        if rule:
            rules.setdefault(rule.casefold(), rule)

    compiled = []
    for rule in rules.values():
        parts = []
        for token in rule.split():
            if re.fullmatch(r"[^*]+\*", token):
                parts.append(re.escape(token[:-1]) + r"\w*")
            elif "*" not in token:
                parts.append(re.escape(token))
            else:
                raise ValueError(f"Unsupported wildcard syntax in watchlist rule {rule!r}.")
        compiled.append((rule, re.compile(r"(?<!\w)" + r"\s+".join(parts) + r"(?!\w)", re.I)))
    return compiled


def scan(path, rules):
    raw = path.read_bytes()
    lines = decode_text(raw).splitlines()
    extension = path.suffix.lower()
    if extension == ".srt":
        rows, issues, cue_count = srt_lines(lines)
    else:
        rows = [CaptionLine(number, line) for number, line in enumerate(lines, 1)]
        issues, cue_count = [], None

    matches = []
    section_start = 0
    while section_start < len(rows):
        section_end = section_start + 1
        while section_end < len(rows) and rows[section_end].section == rows[section_start].section:
            section_end += 1
        section = rows[section_start:section_end]
        starts, position = [], 0
        for row in section:
            starts.append(position)
            position += len(row.text) + 1

        text = "\n".join(row.text for row in section)
        for rule, pattern in rules:
            for match in pattern.finditer(text):
                start_index = bisect_right(starts, match.start()) - 1
                end_index = bisect_right(starts, match.end() - 1) - 1
                first, last = section[start_index], section[end_index]
                result = {
                    "line_start": first.number,
                    "line_end": last.number,
                    "column_start": match.start() - starts[start_index] + 1,
                    "matched_text": match.group(),
                    "watchlist_rule": rule,
                    "context": "\n".join(
                        row.text for row in section[max(0, start_index - 1):end_index + 2]
                    ),
                }
                if extension == ".srt":
                    result.update(cue_start=first.cue, cue_end=last.cue,
                                  time_start=first.start, time_end=last.end)
                matches.append(result)
        section_start = section_end

    matches.sort(key=lambda row: (row["line_start"], row["column_start"],
                                  row["line_end"], row["watchlist_rule"]))
    normalized = " ".join(" ".join(row.text for row in rows).split())
    return {
        "source": str(path.resolve()),
        "format": extension.removeprefix("."),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "physical_lines": len(lines),
        "cue_count": cue_count,
        "normalized_caption_sha256": hashlib.sha256(normalized.encode("utf-8")).hexdigest(),
        "issues": issues,
        "matches": matches,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="TXT or SRT files")
    parser.add_argument("--watchlist", type=Path,
                        default=Path(__file__).resolve().parents[1] / "references" / "watchlist.txt")
    args = parser.parse_args()

    try:
        raw = args.watchlist.read_bytes()
        rules = compile_watchlist(raw)
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(2, f"Could not load watchlist: {error}\n")

    files = []
    for path in args.files:
        try:
            if path.suffix.lower() not in {".txt", ".srt"}:
                raise ValueError("Expected a .txt or .srt file.")
            files.append(scan(path, rules))
        except (OSError, UnicodeError, ValueError) as error:
            files.append({"source": str(path), "error": str(error)})

    report = {
        "watchlist_sha256": hashlib.sha256(raw).hexdigest(),
        "watchlist_rules": len(rules),
        "files": files,
    }
    print(json.dumps(report, indent=2))
    return int(any(file.get("issues") or file.get("error") for file in files))


if __name__ == "__main__":
    sys.exit(main())
