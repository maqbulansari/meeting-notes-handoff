# Extraction & Disambiguation Rules

Use these rules when raw meeting notes are messy, conversational, or incomplete.

## 1. Confirmed Decision vs. Tentative Proposal

| Cue in Raw Notes | Classification |
| --- | --- |
| "Agreed to...", "We're going with...", "Approved...", "Decision: ...", "Confirmed..." | **Key Decisions** (`Confirmed`) |
| "Maybe we should...", "What if we...", "Let's think about...", "Option A vs Option B" | **Open Questions & Deferred Topics** |
| "Tabled until next week", "Revisit after launch", "Out of scope for now" | **Open Questions & Deferred Topics** |

## 2. Action Items & Ownership

- **Implicit owner:** Only assign an owner if the notes clearly tie the person to the task (e.g., `"@Priya will send the deck"` or `"Priya: I'll check logs"`). If a sentence says `"Someone needs to update the docs"` or `"We should ping legal"`, set Owner to `[Unassigned]`.
- **Relative dates:** Preserve stated relative dates verbatim (e.g., `"Friday EOD"`, `"Next Tuesday"`) alongside an ISO date only if the meeting date is explicitly known; otherwise keep the exact wording from the notes or `[TBD]` when no date is given.
- **Conditional tasks:** Include the condition in `Status / Notes` (e.g., `"Blocked on API key from vendor"`).

## 3. Blockers vs. Risks

- **`[Blocker]`:** Something actively preventing work right now (e.g., `"Staging DB is down"`, `"Waiting on security sign-off to deploy"`).
- **`[Risk]`:** A potential problem that has not blocked work yet (e.g., `"Vendor might delay Q3 SDK"`, `"Traffic spike could exceed current rate limit"`).

## 4. Participants & Speakers

- Extract names from attendee headers, speaker labels (`Alex:`), or `@mentions` of people present in the discussion.
- Do **not** list people merely referenced in passing as meeting participants unless the notes indicate they attended.

## 5. Non-English or Informal Shorthand

- Expand obvious shorthand only when unambiguous from context; otherwise keep exact acronyms/IDs untouched (`P0`, `SOC2`, `ENG-412`).
- Never smooth over contradictions in the notes—record the conflict as an Open Question.
