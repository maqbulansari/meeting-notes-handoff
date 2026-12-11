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
