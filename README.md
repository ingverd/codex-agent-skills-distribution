# Codex Agent Skills

A curated collection of 39 reusable skills for Codex and compatible skill-aware coding agents. This is a standalone distribution, not a backup of an installed agent's personal workspace.

## What's included

- Engineering: design, specifications, planning, implementation, testing, review, security, performance, documentation, CI and release.
- Coordination: task handoffs, chat restart, and explicitly authorized batch delivery.
- Design and interaction: design engineering, gestures, prototypes and frontend engineering.
- Utilities: idea refinement, interviews, model and Windows update workflows.

Each skill lives in its own directory with a `SKILL.md`. Shared reference material lives under `references/`. See the skill itself for dependencies, prerequisites and boundaries. Installing a skill does not grant authorization to perform any action described in it.

## Installation

Clone this repository into a separate directory and review the skills you need. Copy selected skill directories (including their supporting files) into the skill directory supported by your Codex installation, commonly `~/.codex/skills/`, and copy the shared `references/` directory alongside them if needed. Do not overwrite your existing skills without reviewing the differences. Some skills depend on others or on local tooling; consult their descriptions.

## Updates

The collection is deliberately separate from any personal development workspace. See [UPDATING.md](UPDATING.md) for a review-first import procedure. No automation publishes changes, configures tools, or changes access.

## Attribution and licenses

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Original contributions by the maintainer are available under the [MIT License](LICENSE). Third-party materials retain their applicable upstream licenses; the root MIT license does not replace them. The distribution is not an official OpenAI product.
