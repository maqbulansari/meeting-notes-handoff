# INC-418 Postmortem Call (2026-05-02)
Present: Elena (SRE), Marcus (Backend), Linh (Support Lead)

- Root cause confirmed: Redis connection pool exhaustion after v2.14.3 deploy increased retry multiplier from 2x to 5x.
- Decision: Roll back retry multiplier to 2x immediately and add pool-saturation alert at 80% threshold.
- Marcus: I'll open the hotfix PR for the 2x retry config right after this call (today, May 2).
- Elena: I'll configure the 80% Redis pool-saturation PagerDuty alert by 2026-05-04.
- Linh: Customers on Enterprise tier asked for an RCA summary—I'll send the external status update once Marcus merges the hotfix.
- Risk noted by Elena: Traffic is expected to spike 30% during Monday's webinar, so if the hotfix isn't deployed before Monday 09:00 UTC we could hit another timeout wave.
- Open question: Should we move session cache to a dedicated Redis cluster in Q3? Needs architecture review.
