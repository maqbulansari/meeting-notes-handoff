# Meeting Handoff: INC-418 Postmortem Call

- **Date:** 2026-05-02
- **Participants:** Elena (SRE), Marcus (Backend), Linh (Support Lead)
- **Source Context:** Postmortem review of INC-418 covering Redis connection pool exhaustion root cause, immediate hotfix and alerting decisions, and webinar traffic risk.

## Key Decisions
- **Confirmed:** Roll back the v2.14.3 retry multiplier from 5x to 2x immediately — *Rationale:* The 5x retry multiplier caused Redis connection pool exhaustion.
- **Confirmed:** Add a Redis pool-saturation alert at the 80% threshold — *Rationale:* Detect pool saturation before incident impact.

## Action Items
| Task | Owner | Due Date | Status / Notes |
| --- | --- | --- | --- |
| Open hotfix PR to revert retry multiplier config to 2x | Marcus | 2026-05-02 | Immediate priority after call |
| Configure 80% Redis pool-saturation PagerDuty alert | Elena | 2026-05-04 | New |
| Send external RCA status update to Enterprise tier customers | Linh | [TBD] | Dependent on Marcus merging the hotfix |

## Blockers & Risks
- **[Risk]:** Expected 30% traffic spike during Monday's webinar could trigger another timeout wave if the hotfix is not deployed before Monday 09:00 UTC — *Impact / Owner:* Potential repeat outage ([Unassigned])

## Open Questions & Deferred Topics
- Whether to move the session cache to a dedicated Redis cluster in Q3 — *Follow-up:* Needs architecture review ([Needs owner])
