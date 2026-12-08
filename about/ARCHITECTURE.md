# Architecture

The repository uses progressive disclosure: skill metadata describes when to activate; `SKILL.md` provides the workflow; optional `references/` contains deeper historical material loaded only when relevant. Human-facing sheet templates live in `about/`, outside the skill. Examples are data, not commands.

```mermaid
flowchart LR
 A[One creative brief + references] --> B[Inventory and continuity register]
 B --> C[Beat sheet and shot plan]
 C --> D[Supported image, video and audio tools]
 D --> E[Assembly and continuity review]
 E --> F[Video + project artifacts]
 H[Optional historical resources] -. context only .-> B
```

## Decisions

- A named `SKILL.md` is discoverable by skill-compatible agents. Optional history is separated so F1-specific material does not override arbitrary vehicle briefs.
- `about/` contains example reference-sheet prompts, available to readers without being injected into the skill.
- `examples/` stores the two supplied videos and visual boards. They are examples, not required production inputs.
- `scripts/validate.py` checks skill metadata and expected assets without network access or model calls. CI runs the same checks on changes.
- The skill routes to currently available provider tools; it does not hard-code a vendor or promise access, cost or output.

## Design references

- [Google Agent Skills](https://github.com/google/skills): discovery and installation.
- [Microsoft Agent Skills](https://github.com/microsoft/skills): skill collections and documentation.
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills): installable skills and `skills/` organization.
- [Cloudflare Skills](https://github.com/cloudflare/skills): skill directories and optional references.
- [Agent Skills specification](https://agentskills.io/specification).

These repositories informed the layout; this project is independent and has no company affiliation.
