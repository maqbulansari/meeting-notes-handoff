# Meeting Notes to Action Handoff — Shareable AI Skill

A reusable, cross-agent **AI Skill** (`SKILL.md`) that turns raw meeting notes, call transcripts, or chat threads into a structured, verifiable team handoff—without inventing missing owners, deadlines, or unconfirmed decisions.

Built for the **Handshake AI Skills Studio** mission: *"Turn a Repeat Task Into a Shareable AI Skill."*

---

## Why This Skill Exists

Teams repeatedly paste messy meeting notes into an AI chat and get back inconsistent summaries that:
- Guess owners for tasks nobody volunteered for
- Invent due dates that were never agreed upon
- Mix brainstormed ideas into "Confirmed Decisions"
- Drop blockers or unresolved questions

This skill packages strict extraction rules, a fixed Markdown output schema, and a structural validator so **any teammate** can get the same reliable handoff in a **fresh AI conversation** with zero prior context.

---

## Repository Structure

```text
.
├── README.md
├── LICENSE
└── skills/
    └── meeting-notes-handoff/
        ├── SKILL.md                          # Core Agent Skill definition (YAML frontmatter + workflow)
        ├── assets/
        │   └── handoff-template.md           # Exact output template
        ├── references/
        │   ├── extraction-rules.md           # Disambiguation rules (tentative vs. confirmed, implicit owners)
        │   └── quality-checklist.md          # Pre-response self-check rubric
        ├── scripts/
        │   └── validate_handoff.py           # Zero-dependency Python validator for output schema
        └── tests/
            ├── test_validate_handoff.py      # Unit tests for the validator
            └── cases/
                ├── 01-messy-product-sync/    # Product sync with missing owner + blocker + deferred item
                ├── 02-incident-postmortem/   # Engineering postmortem with timestamps + risk
                └── 03-sparse-notes-edge-case/# Minimal notes testing anti-hallucination guardrails
```

---

## Installation

### Option 1: Install via Skills CLI (Cross-Agent)

Once this repository is published to GitHub, install the skill into your project or global agent environment:

```bash
# Project-local install
npx skills add <your-github-username>/<your-repo-name>

# Global install (available across all projects)
npx skills add <your-github-username>/<your-repo-name> --global
```

### Option 2: Manual Install (Claude Code, Cursor, Codex, Antigravity)

Copy the `skills/meeting-notes-handoff/` folder into your tool's skills directory:

- **Project-scoped (`.agents/skills/` or `.claude/skills/`):**
  ```bash
  mkdir -p .claude/skills
  cp -R skills/meeting-notes-handoff .claude/skills/meeting-notes-handoff
  ```
- **User-global (`~/.claude/skills/` or `~/.agents/skills/`):**
  ```bash
  mkdir -p ~/.claude/skills
  cp -R skills/meeting-notes-handoff ~/.claude/skills/meeting-notes-handoff
  ```

### Option 3: Any LLM Chat (No CLI Required)

Open a **fresh chat**, attach or paste `skills/meeting-notes-handoff/SKILL.md` as instructions, and then paste your raw meeting notes.

---

## How to Use

Invoke the skill by name or ask naturally in a fresh session:

- `Use /meeting-notes-handoff on these notes:` followed by pasted notes or a file path
- `Turn these raw meeting notes into an action handoff.`

---

## Real-World Example

### Input (`tests/cases/01-messy-product-sync/input.md`)

```text
Q2 Onboarding Redesign Sync - Apr 14, 2026
Attendees: Maya (PM), Devon (Eng), Priya (Design), Sam (QA)

Maya: okay quick sync on onboarding v2. main thing is users are dropping off at step 3 (workspace invite).
Priya: yeah the modal feels super cluttered, I showed two mocks yesterday. Everyone liked Option B (progressive disclosure). Let's officially lock Option B so eng can start.
Devon: works for me. I'll wire up the new Step 3 React component and feature flag `onboarding_v2` by Friday EOD.
Maya: great. Also we need to update the analytics funnel events before shipping—someone needs to audit the Mixpanel event names, not sure who yet.
Sam: heads up, staging auth has been throwing 502s since this morning so QA can't verify the invite flow until infra restarts the auth pod.
Devon: yikes, yeah that's blocking my integration tests too.
Priya: oh should we also change the welcome email copy? maybe we could A/B test two subject lines next sprint, haven't talked to growth yet.
Maya: let's park the email copy A/B test for next sprint planning. Also, Sam can you write the regression checklist for the invite flow once staging is back?
Sam: yep, I'll draft the checklist by next Tuesday.
Maya: cool. One more thing—what happens if a user skips workspace invite completely? Do we show a banner later? We should ask Growth before finalizing.
```

### Output (`tests/cases/01-messy-product-sync/expected-output.md`)

```markdown
# Meeting Handoff: Q2 Onboarding Redesign Sync

- **Date:** 2026-04-14
- **Participants:** Maya (PM), Devon (Eng), Priya (Design), Sam (QA)
- **Source Context:** Sync on onboarding v2 drop-offs at step 3 (workspace invite), UI direction, engineering/QA tasks, and staging blockers.

## Key Decisions
- **Confirmed:** Adopt Option B (progressive disclosure) for the step 3 workspace invite UI — *Rationale:* Reduces modal clutter where users are dropping off and unblocks engineering.

## Action Items
| Task | Owner | Due Date | Status / Notes |
| --- | --- | --- | --- |
| Implement the new Step 3 React component behind feature flag `onboarding_v2` | Devon | Friday EOD | Blocked on staging auth 502s for integration tests |
| Audit Mixpanel analytics funnel event names before shipping | [Unassigned] | [TBD] | Needs owner assignment |
| Draft the regression checklist for the invite flow | Sam | Next Tuesday | Dependent on staging auth recovery |

## Blockers & Risks
- **[Blocker]:** Staging auth has been throwing 502s since morning, preventing QA invite-flow verification and Devon's integration tests — *Impact / Owner:* Blocks QA and engineering testing until infra restarts the auth pod ([Unassigned])

## Open Questions & Deferred Topics
- Whether to A/B test two welcome email subject lines — *Follow-up:* Deferred to next sprint planning; Growth not yet consulted
- What UX to show if a user skips the workspace invite step completely (e.g., showing a banner later) — *Follow-up:* Ask Growth before finalizing ([Needs owner])
```

Notice how the skill:
- Marks the Mixpanel audit as `[Unassigned]` / `[TBD]` instead of guessing an owner or deadline
- Places the email A/B test and skip-flow question in **Open Questions & Deferred Topics** instead of **Key Decisions**
- Captures the staging 502 outage as an explicit `[Blocker]`

---

## Testing & Validation

### 1. Fresh-Context Prompt Testing

Test the skill in a brand-new AI conversation (with no prior history) using the three fixture inputs in `skills/meeting-notes-handoff/tests/cases/`:
1. `01-messy-product-sync/input.md` — mixed owners, missing deadline, active blocker, deferred item
2. `02-incident-postmortem/input.md` — multi-decision incident review + future traffic risk
3. `03-sparse-notes-edge-case/input.md` — sparse notes with zero confirmed decisions and missing metadata

### 2. Automated Structural Validation

Run the included Python validator against any generated handoff file (Python 3.9+, standard library only):

```bash
python3 skills/meeting-notes-handoff/scripts/validate_handoff.py path/to/your-handoff.md
```

Run the full unit test suite (including all three test case fixtures):

```bash
python3 -m unittest discover -s skills/meeting-notes-handoff/tests -v
```

---

## Contributing & Customizing

Issues and pull requests are welcome:
- Add new edge-case fixtures under `skills/meeting-notes-handoff/tests/cases/`
- Customize output columns in `SKILL.md` and `assets/handoff-template.md` (and keep `scripts/validate_handoff.py` in sync)
- Submit improvements to disambiguation rules in `references/extraction-rules.md`

---

## License

MIT — see [LICENSE](LICENSE).
