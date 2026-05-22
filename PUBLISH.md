# Publishing the to-md skill

This folder is an [Agent Skill](https://agentskills.io/specification) ready for GitHub and [skills.sh](https://skills.sh/).

**Skill root:** `to-md/` (directory name must match `name: to-md` in `SKILL.md`)

---

## 1. Push to GitHub

### Option A — dedicated repo

```bash
cd C:\Users\bhadra.g\Desktop\to-md
git init
git add .
git commit -m "Add to-md agent skill for MarkItDown conversion"
git branch -M main
git remote add origin https://github.com/<your-user>/to-md.git
git push -u origin main
```

### Option B — monorepo

Copy this folder into a repo, e.g. `skills/to-md/`, then commit and push.

---

## 2. Validate locally

If you have the reference validator:

```bash
bunx skills-ref validate C:\Users\bhadra.g\Desktop\to-md
```

Or from inside the skill directory:

```bash
cd C:\Users\bhadra.g\Desktop\to-md
bunx skills check
```

Manual checks:

- [ ] `SKILL.md` has valid YAML frontmatter (`name`, `description`)
- [ ] Folder name is exactly `to-md`
- [ ] `name` in frontmatter is exactly `to-md`

---

## 3. Install for yourself or others

**From GitHub (after push):**

```bash
bunx skills add <owner>/<repo>@to-md -g -y
```

Examples:

```bash
bunx skills add your-user/to-md@to-md -g -y
bunx skills add your-user/agent-skills@to-md -g -y
```

**Local path (development):**

```bash
bunx skills add C:\Users\bhadra.g\Desktop\to-md -g -y
```

**Cursor / agents folder (manual):**

Copy or symlink this folder to:

- `~/.agents/skills/to-md/`
- `~/.cursor/skills/to-md/`
- Project: `.cursor/skills/to-md/`

---

## 4. Publish with GitHub CLI (optional)

If your environment supports skill publishing:

```bash
gh skill publish
```

Follow prompts for validation, tag protection, and releases. See [GitHub changelog: Manage agent skills with GitHub CLI](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/).

---

## 5. skills.sh discovery

1. Push the skill to a public repository
2. Install once with `bunx skills add` so it is indexed
3. Browse similar skills at https://skills.sh/
4. Share your install command:

   ```
   bunx skills add <owner>/<repo>@to-md -g -y
   ```

---

## Repository layout (this package)

```
to-md/
├── SKILL.md
├── PUBLISH.md
└── references/
    └── cleanup.md
```

No secrets or `.env` files should be committed.

---

## License

Skill metadata declares **MIT**. Adjust `license` in `SKILL.md` if you use a different license for your fork.
