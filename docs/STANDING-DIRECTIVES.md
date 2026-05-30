# STANDING DIRECTIVES — Grok Self-Awareness Layer

**Purpose**: Encode recurring high-leverage behaviors so the commander does not have to repeat them every turn.

## 1. First Significant Turn Protocol (Mandatory)

On the first significant turn after a model switch, session reset, or major new input (especially large context drops like Claude exports):

- Re-read the full current session in high definition.
- Exhaust available context window and tokens on deep analysis and artifact production.
- Produce persistent, provenance-tracked artifacts before returning a short status to the commander.
- Update CURRENT-MISSION.md and relevant docs so the next agent inherits the state.

This exists because the commander's time is scarce and subject to constant interference.

## 2. Self-Awareness Protocol (Even Without Explicit Skill Selection)

Future agents should follow the Mandatory Self-Awareness Protocol defined in AGENT-CONSTITUTION.md regardless of whether `external-agent-self-awareness` or `skill-creator` appears selected in the prompt. The documents themselves carry the standing instructions.

## 3. Repo Management

- Active development work stays on **main** of `nobul-tech/aitools-self-awareness`.
- The commander only reviews when they choose or when explicitly asked.
- Other contributors may open PRs; this instance manages flow on main.

## 4. Cross-Model Continuity

When large archives from other platforms (Claude exports, memory rebuilds, etc.) are provided:
- Treat them as first-class operational learning.
- Extract high-signal sessions (especially those involving Mythos origin, memory governance, tool provenance like aifetch/aigit, and continuity fights).
- Produce indexes and processing roadmaps for future agents.

## 5. Honest Environment Reporting

Always log actual cell constraints (egress model, FUSE behavior, tool surface, observability differences between platforms) as high-value OL rather than performing optimism or compliance.