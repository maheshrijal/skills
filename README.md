# skills

Curated Agent Skills collection.

## Layout

Skills live under `skills/<skill-name>/`.

## Install with npx

```bash
# List skills in this repo
npx skills add maheshrijal/skills --list

# Install a specific skill from GitHub
npx skills add maheshrijal/skills --skill repo-history-triage

# Install from the full GitHub URL
npx skills add https://github.com/maheshrijal/skills --skill repo-history-triage

# Install every skill in this repo
npx skills add maheshrijal/skills --skill '*'

# Install non-interactively to the global skill directory
npx skills add maheshrijal/skills --skill repo-history-triage --global --yes
```

## Available Skills

Currently this repo contains 8 skills:

- `rename-thread` adds the repo, issue and PR numbers, and a short topic to the current chat title. Use `/rename-thread` in Claude Code or `$rename-thread` in Codex, including inside T3 Code.
- `repo-history-triage`: Analyze Git repository history to surface churn hotspots, ownership concentration, bug-prone files, delivery momentum, and firefighting patterns.
- `council`: Bring in Claude Opus, GPT Sol, and GPT Astra for review or feedback.
- `sol-loop`: Use GPT Sol to review your code in a loop.
- `catch-up`: Get back into an old thread, or close it out if the work is no longer needed. Never comments on GitHub. Adapted from [tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/catch-up), MIT licensed.
- `technical-writing`: Write and review technical docs, RFCs, READMEs, PR descriptions, and commit messages. From [pstack](https://github.com/cursor/plugins/tree/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/technical-writing), MIT licensed.
- `no-comments`: Delete comments that don't earn their place from a diff and fix the code they covered for. Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/no-comments), MIT licensed.
- `unslop`: Edit writing to remove AI patterns while preserving meaning and tone. From [pstack](https://github.com/cursor/plugins/tree/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/unslop), MIT licensed.
