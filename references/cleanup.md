# Markdown cleanup reference (to-md)

Apply after MarkItDown conversion. Edit the output `.md` in place unless the user wants a separate cleaned copy.

## Order of operations

1. Strip Unicode artifacts
2. Remove page boilerplate (numbers, repeated headers/footers)
3. Fix hyphenation and paragraph wraps
4. Normalize headings and lists
5. Clean tables
6. Collapse excessive blank lines
7. Trim trailing whitespace on every line

---

## Unicode and invisible characters

Remove these when they are not intentional:

| Character | Code | Notes |
|-----------|------|-------|
| Zero-width space | U+200B | Common PDF leak |
| Zero-width no-break | U+FEFF | BOM artifact |
| Soft hyphen | U+00AD | Often wrong in body text |

**Regex (many editors / Python):**

```python
import re
text = re.sub(r"[\u200b\ufeff\u00ad]", "", text)
```

---

## Page numbers and footers

**Delete entire lines that match:**

- Only digits: `^\d{1,4}$`
- Page N: `^Page\s+\d+\s*$` (case-insensitive)
- Page N of M: `^Page\s+\d+\s+of\s+\d+\s*$`

**Examples to remove:**

```
3
12
Page 5
Page 3 of 12
```

Keep inline references like "see page 5" inside sentences.

---

## Repeated headers and footers

PDFs often repeat the same title or copyright line on every page.

**Heuristic:** If the same non-empty line (after trim) appears **4 or more times** and is short (< 120 chars), and it is not a list item or heading, remove all but the first occurrence—or remove all if it is clearly boilerplate (e.g. document title alone between sections).

Do not remove legitimate repeated list items or table headers without checking context.

---

## Hyphenation across line breaks

PDF line breaks often split words with a trailing hyphen.

**Pattern:** word ending with `-` at end of line, continuation on next line.

**Before:**

```markdown
This docu-
ment describes the plan.
```

**After:**

```markdown
This document describes the plan.
```

**Regex (multiline):**

```python
import re
text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
```

Re-run after other edits in case new breaks appear.

---

## Paragraph hard wraps

Inside normal paragraphs (not code fences, not block quotes, not list items), join a line that ends without sentence-ending punctuation when the next line starts lowercase or continues the thought.

**Skip when:**

- Next line starts with `#`, `-`, `*`, `|`, `>`, or a digit followed by `.` (ordered list)
- Current line is inside ` ``` ` fenced code
- Line is a table row (`|`)

**Conservative approach:** Only merge when the previous line does not end with `.` `!` `?` `:` and the next line begins with a lowercase letter.

---

## Headings

| Problem | Fix |
|---------|-----|
| `##Title` | `## Title` |
| `###  Title` | `### Title` (single space) |
| Empty heading `##` | Remove or fill from context |
| Duplicate H1 | Keep one top-level title; demote extras to H2 if needed |

ATX headings need a space after the hash run per CommonMark.

---

## Lists

- Use one bullet style per list (`-` preferred)
- Ensure blank line before a list when required for correct parsing
- Orphan bullet: line with only `-` or `*` — merge with previous item or delete
- Broken numbered lists: renumber `1.` `1.` `1.` if MarkItDown emitted lazy numbers (optional: normalize to sequential)

---

## Tables

- Remove rows that are only pipes and spaces: `| | |`
- Align pipes loosely; do not over-pad
- Split cells that contain obvious page-break text
- If a table is clearly broken (one column per line), flag for manual review instead of aggressive auto-merge

---

## Blank lines and whitespace

- Collapse 3+ consecutive newlines to 2
- Trim trailing spaces and tabs on each line
- Single newline at end of file (optional)

---

## OCR and garbage detection

Flag for user review (do not delete content blindly) if:

- A line is > 50 identical characters (`aaaaaa...`)
- Large blocks of punctuation with no letters
- Entire sections are ALL CAPS noise

---

## Full before/after example

### Before

```markdown
CONFIDENTIAL — Internal Use Only
7

##Quarterly Results
Revenue increased across all seg-
ments in Q4.

CONFIDENTIAL — Internal Use Only
8

| Metric | Value |
| | |
| Revenue | 10M |

CONFIDENTIAL — Internal Use Only
9
```

### After

```markdown
## Quarterly Results

Revenue increased across all segments in Q4.

| Metric | Value |
| Revenue | 10M |
```

**Changes applied:** removed footer lines and page numbers; fixed heading spacing; joined hyphenation; removed empty table row; dropped repeated confidential banner (4+ occurrences).

---

## Reporting template

Use when closing the task:

```markdown
**Conversion complete**
- Input: `path/to/file.pdf`
- Output: `path/to/file.md`
- Cleanup: removed page numbers, joined hyphenation, deduplicated headers, normalized headings
- Review: table on page ~8 may need manual column check
```
