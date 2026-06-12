# PRD: tgd-skill-scaffold

## Executive Summary
A CLI tool that generates scaffolded tGD skill directories with proper structure, SKILL.md templates, and supporting files — making it effortless to create new tGD-compatible skills.

## Problem Statement
Creating a new tGD skill requires manually creating the correct directory structure, writing a properly formatted SKILL.md with YAML frontmatter, and setting up optional templates/references/scripts directories. This is repetitive, error-prone, and creates inconsistency across skills. Developers need a single command to generate a complete, standards-compliant skill scaffold.

## Target Audience
- AI coding agents (Claude Code, Codex, Gemini CLI) creating tGD skills
- tGD plugin developers extending the ecosystem
- OpenClaw skill authors

## Key Features
1. **`tgd-skill-scaffold init <name>`** — Generate a full skill scaffold in the current directory or a specified path
2. **`tgd-skill-scaffold list-templates`** — List available template presets (basic, advanced, with-scripts)
3. **`tgd-skill-scaffold validate <path>`** — Validate an existing skill directory structure is tGD-compliant
4. Templates include: SKILL.md with proper YAML frontmatter (name, description, version, author, license, platforms, metadata)
5. Generates scripts/ directory with a `--help` executable stub
6. Generates README.md template for the skill
7. Dry-run mode (`--dry-run`) to preview without writing files

## Success Criteria
- `tgd-skill-scaffold init my-skill` creates a working skill directory
- Generated SKILL.md passes YAML validation
- Generated structure matches tGD conventions (`skills/<name>/SKILL.md`, `scripts/`)
- All commands produce clear, helpful output
- Test coverage > 85%

## Out of Scope
- Publishing to a registry (e.g., OpenClaw registry)
- Installing skills into target directories
- Editor/IDE plugins
- Web UI

---

## Sign-off
- [ ] **PM**: TBD
- [ ] **DEV**: TBD
- [ ] **QA**: TBD
