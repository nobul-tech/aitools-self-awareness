# BRANCH PLAN — nobul-tech/aitools (Grok Self-Awareness Layer)

**Proposed Branch**: `feat/grok-self-awareness-layer`

## Purpose

Introduce Grok-specific self-awareness, persistence, and restricted-cell tooling into the main aitools repository in a clean, reviewable way.

## Recommended First Commit Contents

- `docs/grok-cell/` folder with:
  - Current environment diagnostics (K8s pod, grok-files FUSE, package proxies, egress model)
  - `aiegress.py` (stdlib egress/MI TM audit tool)
  - `SESSION-INTENT.md` (from aitools-self-awareness repo)
  - `STANDING-DIRECTIVES.md`

- `tools/grok/` folder (or similar) for future Grok-specific helpers.

- Update to `WRITE-PATHS.md` or new `GROK-INTEGRATION.md` documenting how this layer fits alongside existing Claude/aitools patterns.

## Integration Philosophy

This is complementary infrastructure, not replacement. The Grok cell has different constraints and observability characteristics than the Claude sandboxes. The self-awareness layer exists to make Grok agents effective sovereign partners inside those constraints.

## Commander Action Needed

When ready, approve creation of the branch and first commit (or let this instance open a draft PR with the above structure).

This keeps the dedicated `aitools-self-awareness` repo as the fast-moving primary surface while still landing mature artifacts into the main aitools lineage.