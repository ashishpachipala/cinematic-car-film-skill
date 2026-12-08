# Cinematic Car Film — Agent Skill

Turn one creative brief, character and vehicle references, and optional Markdown files into a structured workflow for a cinematic car or racing film. The skill supports any vehicle, setting, theme, and visual style.

> The skill provides instructions, not a video model. Generating a film requires a compatible video tool and any necessary provider access.

## Install

```bash
npx skills add ashishpachipala/cinematic-car-film-skill --skill cinematic-car-film
```

Choose Codex when prompted. Alternatively copy `skills/cinematic-car-film` to `~/.codex/skills/cinematic-car-film/`. See [installation](about/INSTALLATION.md).

## Use with one prompt

Attach your character, vehicle, location or product references and any relevant Markdown brief, then ask:

> Use `$cinematic-car-film` to create a 30-second night race through a futuristic city. Use my attached driver, car and location sheets, with the story and visual style in my Markdown brief.

The skill inventories sources, creates a beat and shot plan, maintains asset continuity, discovers suitable tools, and works toward a generated and checked video. It records missing references and limitations rather than presenting a plan as a finished film.

## Watch the examples

- [Original 26-second race draft](examples/video/original-race-26s.mp4)
- [Second 22.79-second racing clip](examples/video/trim-22s.mp4)
- [Character sheets](examples/character/) · [15 individual car sheets](examples/cars/) · [Combined car board](examples/cars/00_All_15_Cars_Combined.jpg)

The source project used Higgsfield and Seedance 2.5; the exact generation job corresponding to the original local file was not independently established. The second clip's production history is not established. The later 15-car inventory is a reference collection; not all 15 sheets are verified inputs to either clip. See [provenance](about/PROVENANCE.md).

## About

- [Prompts for character, car and environment sheets](about/ASSET_SHEET_PROMPTS.md)
- [Architecture and design decisions](about/ARCHITECTURE.md)
- [Historical Markdown resources](skills/cinematic-car-film/references/INDEX.md)
- [Media and licensing](about/MEDIA_RIGHTS.md)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

```text
skills/cinematic-car-film/
  SKILL.md                 Discoverable skill and workflow
  agents/openai.yaml       Codex interface metadata
  references/              Optional research and historical Markdown
about/                     Human-facing guides and sheet prompts
examples/                  Two videos and reference sheets
scripts/                   Repository checks
```

The skill and repository-authored documentation are open source under MIT. Supplied videos, celebrity likenesses, vehicle sheets, marks and other third-party references have separate, unverified rights and are not licensed by the code license. This independent fan project is not endorsed by Brad Pitt, F1, Apple, Higgsfield or any racing team.

