# Contributing

## Adding a skill

Each skill is one directory under `skills/` containing one `SKILL.md`. No scripts, no dependencies, no extra files unless the skill genuinely requires them.

## Required structure

````
---
name: <directory-name>
description: Use when <triggering conditions>, to <what the skill does>.
---

# <Title>

## When to use this skill
## Core principle
## Procedure
## Required output format
## Stop conditions / escalation triggers
## Short examples
````

## Naming

- Directory name **must** exactly match the YAML `name` field.
- Lowercase letters, numbers, and hyphens only.
- Prefer verb-first or noun-noun names describing what the skill does (`boundary-definition`, not `definition-boundary`).

## Description

- Start with `Use when ...`.
- List concrete triggers an agent can recognize.
- Do not summarize the procedure — descriptions that summarize workflow create a shortcut agents will take instead of reading the skill.

## Style

- No emojis.
- Direct and operational. Engineers scan; they do not read prose.
- Prefer checklists, tables, and short examples over paragraphs.
- Replace vague advice ("be careful") with observable steps.

## Validate locally

```bash
python scripts/lint-skills.py
```

The same check runs in CI on every push and pull request.

## Pull requests

- One skill per PR when possible.
- Include the skill's "Use when" trigger and a one-line summary in the PR body.
- Note any composition relationships with existing skills.
