# YT Risk Auditor

An Agent Skill for auditing YouTube TXT transcripts and SRT captions. It identifies words worth checking for a targeted bleep, flags claims that need evidence, and keeps the surrounding context. A watchlist hit is a cue to review the passage. YouTube's advertiser guidance and the finished video determine how it may be treated.

## Install

### Codex, Gemini CLI, Cursor, and Claude Code

Choose one destination from the table. The paths below end in the skill folder, `yt-risk-auditor`. Use a project path from the project root, or a user path to share the skill across projects on that machine.

| Agent | Project folder | User folder | How to use it |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/yt-risk-auditor` | `~/.agents/skills/yt-risk-auditor` | In Codex CLI or the IDE, select it with `/skills` or type `$yt-risk-auditor`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.agents/skills/yt-risk-auditor` | `~/.agents/skills/yt-risk-auditor` | Use `/skills list` in Gemini CLI to confirm discovery, then ask to use `yt-risk-auditor`. Run `/skills reload` if you installed it during the session. |
| [Cursor](https://cursor.com/docs/skills) | `.agents/skills/yt-risk-auditor` | `~/.agents/skills/yt-risk-auditor` | In local Agent chat, select `/yt-risk-auditor`. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/yt-risk-auditor` | `~/.claude/skills/yt-risk-auditor` | Type `/yt-risk-auditor`. |

For a user-level install in the shared Codex, Gemini CLI, and Cursor folder, use one of these commands.

**Windows PowerShell**

```powershell
git clone https://github.com/Link-erist/YT-Risk-Auditor.git "$env:USERPROFILE\.agents\skills\yt-risk-auditor"
```

**macOS or Linux**

```sh
git clone https://github.com/Link-erist/YT-Risk-Auditor.git ~/.agents/skills/yt-risk-auditor
```

For Claude Code, use the `.claude` destination from the table. The destination must be empty for a fresh clone. If you already have a Git clone there, update it as shown below. With a GitHub ZIP download, extract the files into the chosen `yt-risk-auditor` folder so `SKILL.md`, `references/`, and `scripts/` are directly inside it.

### Gemini Apps and Claude uploads

From the cloned repository root, create the ZIP for your app. Each command packages the committed skill and its supporting files.

```sh
# Gemini Apps expects SKILL.md at the root of the ZIP.
git archive --format=zip -o ../yt-risk-auditor-gemini.zip HEAD SKILL.md references scripts

# Claude expects a top-level skill folder.
git archive --format=zip --prefix=yt-risk-auditor/ -o ../yt-risk-auditor-claude.zip HEAD SKILL.md references scripts
```

- **Gemini Apps:** Where Skills is available, open **Customize → Skills → Create → Upload**. Select the Gemini ZIP, review the skill, and create it. [Gemini Apps skill upload instructions](https://support.google.com/gemini/answer/17094296?hl=en)
- **Claude:** Enable code execution and file creation. Open **Customize → Skills → Create skill → Upload a skill**, select the Claude ZIP, and enable the uploaded skill. [Claude skill upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Other agents

For an agent that supports [Agent Skills](https://agentskills.io/specification), place the complete `yt-risk-auditor` folder in the agent's documented skill directory. For a chat app without skill installation, give it `SKILL.md`, `references/review-guide.md`, and `references/watchlist.txt` as instructions and reference material for the audit. That setup depends on the app's file, browsing, and execution capabilities.

## Run an audit

Attach a TXT transcript, an SRT caption file, or both. For example:

> Use yt-risk-auditor to review these captions. Show any words worth bleeping, keep the surrounding context, and check consequential claims.

A full audit saves a standalone Markdown review for each supplied format. TXT shows each exact match once with all its line numbers. SRT shows cue IDs and time ranges. High, Medium, and Low apply only to claims and supporting evidence. The reports also include suggested watchlist additions. Ask for a detailed occurrence CSV if you need one.

The optional scanner uses Python 3.10 or later and the standard library. It reads local files and does not contact YouTube or other services. Run it from the cloned skill folder:

```sh
python scripts/scan_transcript.py "transcript.txt" "captions.srt"
```

The scanner reports literal matches and locations. The agent evaluates the surrounding language, sources, and current YouTube guidance. If a host cannot run the scanner, use an equivalent scan and state any verification limits.

## Update

For a Git-based install, run this inside the installed skill folder:

```sh
git pull --ff-only
```

For a ZIP or app upload, download or export the updated skill and replace the installed copy. Keep local watchlist edits before replacing an install.

- [Watchlist](references/watchlist.txt) contains the editable UTF-8 rules, one per line. A trailing `*` matches the rest of a word.
- [Skill instructions](SKILL.md) and the [review guide](references/review-guide.md) define the audit and report format.
- [Codex metadata](agents/openai.yaml) supplies optional display and invocation text.

Keep private transcripts and generated audits outside this public repository.
