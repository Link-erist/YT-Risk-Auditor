# Editorial review conventions

## Detection

The watchlist uses one UTF-8 term, phrase, or rule per line. Ignore blank lines. Compare case-insensitively and normalize whitespace for duplicate detection; retain distinct spellings, grammatical forms, and longer phrases.

- A rule without `*` matches the whole word or phrase, bounded by non-word characters. Do not match `die` inside `diet` or `fuck` inside `fucked` unless a suitable rule exists.
- A trailing `*` expands the preceding prefix within that word only. For example, `victim*` includes `victims` and `victimized`. Treat the star as syntax, not transcript text. Do not let it consume adjacent words.
- Allow phrase whitespace to span line breaks. Report the source start and end lines for cross-line matches. Preserve the original source wording in excerpts.
- Use Unicode-aware boundaries for accented terms. Normalizing case/whitespace does not make `Pizza Gate` and `Pizzagate` equivalent; retain both spelling rules or explicitly report normalization behavior.
- Preserve every raw rule match in the scan. The TXT report groups by matched wording and shows line numbers. SRT reports retain cue and time details. Export the individual rule matches with locations and context to CSV when requested.
- If reporting counts, distinguish rule matches including overlaps, unique matched texts, and distinct passages. Never call all rule matches policy violations.

Broad rules can be noisy: `minor*` matches `minority`, `egg*` matches `eggshells`, `dead*` matches `deadline`, `control*` matches `controller`, and `explicit*` matches `explicitly`. Keep detections visible in the detailed results but explain/exclude innocent uses from recommended edits. Context takes priority over a rule's name.

## Editorial judgment

The creator favors high recall for true crime, conspiracy commentary, sensitive documentaries, and other videos. Flag their chosen terms even in innocent contexts, but explain the distinction. The list also contains medical, historical, disability, identity-related, and mild terms; their inclusion supplies no automatic severity or censorship requirement.

Use practical categories:

- **Word-level edit check:** terms or passages that warrant a targeted edit under the guidance below. Explain the choice in the context of the passage.
- **Context review:** non-graphic factual references, medical/identity/history terms, euphemisms, or ambiguous allegations. Keep where appropriate.
- **Evidence/framing review:** unsupported criminal or medical allegations, guilt by association, insinuations of homicide, or mobilization against identifiable targets. Editing the whole assertion may be necessary.
- **Innocent match:** ordinary language or a different meaning. Examples: phone/battery died, stripped of titles, hanging out, minor acting role, seed of doubt, miscarriage of accountability, and parental consent.

Do not infer child abuse from an ordinary child photo, predation from sexual orientation, or criminal knowledge from association, naming in files, a family embrace, set design, or food references. Do not present ordinary pizza or grape soda as confirmed criminal code. A Pizzagate mention can be discussed; unsupported allegations require separate review. A term describing a group is not inherently a slur.

Preserve negation, attribution, testimony, and relevant uncertainty. Distinguish fictional characters/film scenes from actual events. Do not infer intent from a malfunction, diagnose disease or mental illness from appearance, or equate every favorable court outcome with universal exoneration. In a full review, check consequential factual claims using the source-verification guidance below.

Repeated euphemisms such as unalived do not remove a passage's meaning. `SH`, `s harassment`, `essay`, `PDF file`, `C word`, and similar ambiguous transcriptions need audio checks. Report only what the supplied text says; never claim an uninspected audio track contains a full profanity or inferred phrase.

Only review visuals/audio actually supplied and accessible. A transcript mentioning an image does not mean the image was inspected. Blurring captions does not remove speech, imagery, or underlying allegations. If asked for automated edits, require actual media/timing before preparing precise intervals; line numbers alone are not timing.

## Targeted censoring defaults

Preserve pacing, speech, and meaning. When the concern centers on one spoken word, bleep or mute only enough audio to make that word unintelligible. Match the masking in captions if the word is written on screen. If audio is unavailable, give a line or cue range and label the precise edit point for playback verification. Reserve a wider edit for cases where the concern remains understandable after the word-level edit.

- **Slurs and strong profanity.** Check slurs wherever they appear. Check placement and repetition for strong profanity such as *fuck* and *motherfucker*, and assess titles and thumbnails under their applicable rules. In existing speech, mute or bleep the shortest portion that makes the selected word unintelligible. Widen the edit if the word is still clearly audible. In captions and graphics, mask the selected term or use a suitable replacement and keep the rest legible. Prefer clean wording in editable narration, titles, and thumbnails.
- **Direct terms for sexual violence or abuse.** Flag terms such as *rape*, *molested*, and *child sexual abuse* for context review. Keep brief, factual, non-graphic references and resource labels by default. In editable narration, use a natural, less explicit phrase when it preserves the meaning. Keep exact wording when a charge, allegation, or quotation depends on that specificity. Preserve attribution, negation, and uncertainty in every rewrite.
- **Graphic or descriptive passages.** Review what the viewer would still hear or see after a word edit. Rewrite or trim the graphic detail if it remains clear from the rest of the passage. Review sustained focus, descriptions of child abuse, and graphic visuals at the passage level. Check YouTube's Controversial issues category when child abuse is the main topic, including non-graphic coverage. A word-level edit can preserve the topic and its associated advertiser-suitability concern.
- **Audio and on-screen text.** When both are in scope, flag each occurrence in the supplied narration, clips, captions, graphics, and screenshots. For edits applied to an export, check the audio for audible remnants and check the captions and overlays throughout the affected interval. For transcript-only work, give source locations and mark precise edit boundaries or on-screen occurrences for verification against the media.

For example, in a clip that says "They said I was fucking lying," obscure the profanity at its source and use "They said I was lying" in the caption. Keep a hotline label or a passing, non-graphic reference to an investigation legible.

These are conservative editing defaults. YouTube's advertiser-suitability guidance considers context, focus, and level of detail. Use the policy sources below when a request calls for a current policy judgment.

## TXT and SRT reports

- Detect TXT and SRT by file type. Read TXT as text with physical line numbers. Parse SRT into cue IDs, timing lines, and caption bodies before matching. Use the first matching cue's start and the last matching cue's end for a range. These are cue boundaries. Verify any precise edit against the media.
- Report one full review per supplied transcript. TXT is the primary report when both formats are supplied. If normalized caption text matches and parsing is complete, reuse the editorial findings and evidence and give each report its own verified locations and complete literal match index. If text differs, inspect changed passages in context and include only applicable findings in each report.
- The local scanner accepts UTF-8 (including BOM) and BOM-marked UTF-16. It reads the installed watchlist by default and prints JSON with coverage, hashes, and source locations. A nonzero exit means at least one file is unreadable, unsupported, or contains an SRT parsing issue. Check the reported issues before using the results. Inspect skipped blocks separately if possible.
- Lead with **Spoken-word checks**. Give the exact word or phrase, location, reason, and practical action. Mark ambiguous wording for an audio check. Treat every finding as an item to check. Use no severity ratings or mandatory censor tags based solely on keyword matches.
- Use a visible **Watchlist matches** table for TXT with exactly two columns, **Exact match** and **Lines**. Show each matched wording once in order of first appearance. Group case and whitespace variants while preserving the spelling and casing of the first source occurrence. Keep different spellings, plurals, and longer matched phrases distinct. List unique line numbers in ascending order separated by commas and use compact ranges for consecutive lines. Include every matched location, even for harmless uses. Keep rule names and excerpts in detailed scan output or requested exports.
- Keep cue IDs and timestamp ranges in the SRT index. In the spoken-word checks for either format, group repeated instances of the same word and give their matching locations.
- In a full review, put factual, reputational, policy, and passage-level issues under **Claim and context review**. Use High, Medium, and Low only under **Claims and supporting evidence**. Suggest verification, precise attribution, or a brief wording correction as appropriate. If a bleep leaves the claim or graphic description intact, explain the narrowest accurate fix.

## Checking factual claims

- **High** means verify or correct before publishing. Use it for unsupported accusations, materially misleading claims, or contradictions with serious consequences.
- **Medium** means check the source, attribution, or scope. Use it for unresolved details or claims with partial support where a clarification could preserve the main point.
- **Low** means the main claim is supported and any remaining wording or citation change is minor.
- These ratings describe how urgently the factual wording needs attention. Give the evidence status and action separately from the rating. Keep word-level bleep decisions and ad guidance outside the claim rating.

- Check consequential assertions by default as part of a full review. Focus on the exact claim or implication and the source that could establish it. Prefer official records, court decisions, original research, and attributable first-hand reporting.
- Record whether the evidence supports the wording, supports only part of it, contradicts it, leaves it unverified, or was inaccessible. An allegation in a filing, a name in records, an arrest, and a civil settlement each establish different things. A failure to find evidence leaves the assertion unresolved.
- Give source links and the check date. Preserve who said what and how the claim was qualified. Recommend a source-backed rewrite, clearer attribution, or removal where the evidence does not support the original. Apply that distinction to each format's report.
- Respect a transcript-only request. If browsing or a source is unavailable, name the limitation and the claim that still needs checking.

## Policy sources

Official starting point: https://support.google.com/youtube/answer/6162278

For policy-specific advice, fetch this page and relevant official linked policies during the task. Record when checked, quote minimally, and distinguish the creator's conservative preference from an official requirement. Do not store a timeless banned-word list or claim a guaranteed algorithmic trigger. Separately distinguish advertiser suitability from removal or strikes and factual verification. Check how the current guidance treats obscured and focal profanity, the placement of sensitive language, and whether the subject itself is the central focus. Apply video, title, thumbnail, description, and tag guidance only to the material supplied or clearly identified for review.

## Updating keywords

The authoritative file is `references/watchlist.txt` in the skill currently being used. Resolve relative to that SKILL.md, not to a similarly named workspace export. The initial seed has 690 unique entries; future updates are expected to change that count.

On an explicit edit request:

1. Read current entries. For each proposed addition, distinguish exact presence from broader wildcard coverage; keep a requested exact variant even when a family already detects it.
2. Apply only requested additions/removals/changes. Deduplicate case-insensitively after normalizing whitespace, preserving first spelling and existing order. Do not erase variants or old rules merely because they overlap.
3. Save UTF-8, one entry per line. Reread and verify requested terms, uniqueness, and preservation of unrelated entries. Report counts and actual changes; if already present, say so.
4. If the environment blocks the write, disclose the blocker and provide a prepared updated artifact. Do not claim the installed skill changed.

For suggested additions during audits, save a separate proposal. Avoid treating every ordinary word in a disturbing sentence as a useful new rule. Consider matching variants rather than ever-growing generic prefixes. Review saved earlier proposals when available so recurring suggestions are not presented as newly discovered.

If both a packaged source and an installed copy exist, state which copy changed and synchronize only intended user-owned copies when authorized. An old zip or dated export is a snapshot; it does not update itself.

## Example

Input: `My phone died. A minor acting role. The witness described sex trafficking.`

Report `died` and `minor` as innocent contextual matches, retain the exact `sex trafficking` location for review, and do not declare the whole transcript demonetized. If asked to add `pedophile` and it already appears once in the watchlist, report already present and preserve a single copy.
