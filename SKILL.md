---
name: to-md
description: Converts PDFs and other documents to clean Markdown using the Markitdown CLI, then removes conversion artifacts and normalizes formatting. Use when the user wants PDF/document to Markdown, mentions markitdown, to-md, or document extraction for LLM pipelines.
license: MIT
compatibility: Requires Python 3.10+ and markitdown CLI (pip install markitdown[all]). Network optional after install.
metadata:
  author: bhadra-g
  version: "1.0"
---

# to-md

Convert documents to clean Markdown with [MarkItDown](https://github.com/microsoft/markitdown), then post-process to remove PDF and conversion artifacts.

## When to use

- User provides or points to a PDF, Word, PowerPoint, Excel, HTML, image, or other MarkItDown-supported file
- User asks to convert to Markdown, clean up a conversion, or use `to-md` / `markitdown`
- User needs LLM-ready Markdown from office or PDF sources

## Workflow overview

```
Task Progress:
- [ ] Step 1: Preflight (Python + markitdown CLI)
- [ ] Step 2: Convert with markitdown
- [ ] Step 3: Post-process cleanup (see references/cleanup.md)
- [ ] Step 4: Quality gate and report
```

---

## Step 1: Preflight (sanity check)

Run checks **in order**. If any check fails, **stop** and show the install steps below. Do not attempt conversion.

| Check | Command | Pass |
|-------|---------|------|
| Python 3.10+ | `python --version` or `python3 --version` | Version is 3.10 or higher |
| CLI on PATH | `markitdown --version` | Exit code 0, version printed |
| Package (optional) | `python -c "import markitdown"` | No ImportError |

**Windows:** If `python` is too old, try `py -3.12 --version` and use `py -3.12 -m pip` for install.

### If MarkItDown is missing — tell the user

Repository: **https://github.com/microsoft/markitdown**

**Recommended (all formats):**

```bash
pip install "markitdown[all]"
```

**PDF only:**

```bash
pip install "markitdown[pdf]"
```

**From source:**

```bash
git clone https://github.com/microsoft/markitdown.git
cd markitdown
pip install -e "packages/markitdown[all]"
```

**Requirements:** Python 3.10+. Use a virtual environment if dependencies conflict.

After install, re-run `markitdown --version` before continuing.

---

## Step 2: Convert with MarkItDown

Confirm the input path exists. Default output: same directory, same basename, `.md` extension (unless the user specifies otherwise).

**Single file:**

```bash
markitdown "path/to/input.pdf" -o "path/to/output.md"
```

**Batch — bash:**

```bash
for f in *.pdf; do markitdown "$f" -o "${f%.pdf}.md"; done
```

**Batch — PowerShell:**

```powershell
Get-ChildItem -Path . -Filter *.pdf | ForEach-Object {
  markitdown $_.FullName -o (Join-Path $_.DirectoryName ($_.BaseName + ".md"))
}
```

### Conversion rules

- Use the CLI only; do not wrap the Python API unless the user asks
- Do **not** enable Azure Document Intelligence (`-d`) unless the user explicitly requests it
- Do **not** use `--use-plugins` unless the user explicitly requests plugins (e.g. OCR)
- On failure: capture stderr; suggest format-specific extras (`markitdown[pdf]`, `markitdown[docx]`, etc.)

### Supported inputs (MarkItDown)

PDF, DOCX, PPTX, XLSX/XLS, HTML, CSV, JSON, XML, images, audio, EPUB, ZIP contents, and more. See upstream README for the full list.

| Input | Note |
|-------|------|
| PDF | Full cleanup checklist applies |
| DOCX / PPTX | Watch for repeated slide or section titles |
| XLSX / CSV | Review table column alignment after cleanup |
| Images | OCR output may need heavier artifact removal |
| HTML | Remove stray HTML entities if any remain |

---

## Step 3: Post-process cleanup

After `markitdown` writes the file, **edit the `.md` in place**. Apply the checklist below; for regex patterns and a full before/after example, read [references/cleanup.md](references/cleanup.md).

### Essential cleanup checklist

| Artifact | Action |
|----------|--------|
| Excessive blank lines | Collapse 3+ consecutive blank lines to at most 2 |
| Page numbers / footers | Remove lines that are only digits or match `Page N` / `Page N of M` |
| Hyphenation breaks | Join `word-\ncontinuation` into one word |
| Repeated headers/footers | Drop lines that appear identically 4+ times (page boilerplate) |
| Broken headings | Space after `#`; fix `##Title` → `## Title` |
| List glitches | Normalize `-` / `*` bullets; merge orphaned bullet lines |
| Table noise | Trim pipe tables; remove empty `| |` rows |
| Unicode junk | Remove zero-width chars and stray soft hyphens |
| Trailing whitespace | Trim end of each line |
| Hard wraps | Merge mid-sentence line breaks inside paragraphs (not in code fences or lists) |

### Short before/after example

**Before (raw MarkItDown / PDF):**

```markdown
Company Report
3

##Executive Summary
This docu-
ment outlines Q4 results.

Company Report
4
```

**After (cleaned):**

```markdown
## Executive Summary

This document outlines Q4 results.
```

---

## Step 4: Quality gate and report

Before finishing, verify:

- [ ] Output file exists and is non-empty
- [ ] At least one heading or substantive paragraph remains
- [ ] No long runs of repeated garbage characters (OCR noise)
- [ ] Structure is readable: headings, lists, and tables render sensibly

**Report to the user:**

1. Input and output paths
2. Whether preflight passed
3. Brief bullet list of cleanup actions taken
4. Any sections that may still need manual review (complex tables, figures, scanned pages)

---

## Optional: install this skill for Cursor

From a published repo:

```bash
bunx skills add <owner>/<repo>@to-md -g -y
```

Or copy this folder into `~/.agents/skills/to-md` or `.cursor/skills/to-md`. See [PUBLISH.md](PUBLISH.md) for publishing to skills.sh.
