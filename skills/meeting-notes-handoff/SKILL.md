---
name: meeting-notes-handoff
description: Converts raw, unstructured meeting notes, call transcripts, or Slack threads into a standardized, verified action handoff with decisions, owners, due dates, blockers, and open questions. Use when the user asks to summarize meeting notes, extract action items, or create a team handoff without guessing missing details.
license: MIT
compatibility: Works in any LLM chat or coding agent harness supporting SKILL.md (Claude Code, Codex, Cursor, Antigravity, Gemini CLI). Optional Python 3.9+ validator script included.
metadata:
  author: Maqbool Ansari
  version: "1.0.0"
---

# Meeting Notes to Action Handoff

Transform messy, incomplete, or conversational meeting notes into a crisp, auditable handoff document that teammates can act on immediately—without hallucinating owners, deadlines, or unconfirmed decisions.

## When to Use This Skill

- The user provides raw meeting notes, call transcripts, voice-note dumps, or Slack/chat recaps and asks for a summary, action items, or handoff.
- The user invokes `/meeting-notes-handoff` or asks to turn notes into decisions, owners, blockers, and follow-ups.

## Core Guardrails (Do Not Violate)

1. **Never invent facts:** Only extract people, dates, decisions, and commitments explicitly present in the source notes.
2. **Mark missing metadata explicitly:**
   - Missing meeting date -> `[Not specified]`
   - Missing participants -> `[Not specified]`
   - Action item with no named owner -> `[Unassigned]`
   - Action item with no stated deadline -> `[TBD]`
   - Open question with no clear follow-up owner -> `[Needs owner]`
3. **Separate tentative ideas from confirmed decisions:** Proposals phrased as *"maybe"*, *"we could"*, *"let's consider"*, or unresolved debates belong in **Open Questions & Deferred Topics**, never in **Key Decisions**.
4. **Preserve specificity:** Keep exact ticket IDs, metrics, system names, dates, and quoted constraints verbatim when they affect execution.
5. **Handle empty sections cleanly:** If a section has no items in the source notes, write `None recorded.` rather than omitting the heading or inventing filler.

## Step-by-Step Workflow

1. **Validate Input:**
   - Check whether the user supplied meeting notes (inline text or a readable file path).
   - If the notes are empty, unreadable, or missing, stop and ask the user to paste the notes or provide the file path. Do not generate a sample handoff from memory.
2. **Extract Metadata:**
   - Identify the meeting title (infer a concise, factual title from the topic if none is stated), date, participants, and a one-sentence **Source Context**.
   - List only participants explicitly named or clearly speaking/tagged in the notes.
3. **Classify Items Using `references/extraction-rules.md`:**
   - **Key Decisions:** Explicit agreements, approvals, or chosen paths. Include stated rationale when present; otherwise `[Not specified]`.
   - **Action Items:** Concrete next steps with an explicit verb. Map each to `Task | Owner | Due Date | Status / Notes`. Split multi-owner or multi-step commitments into separate rows if deadlines or owners differ.
   - **Blockers & Risks:** Tag active impediments as `[Blocker]` and potential/future concerns as `[Risk]`. Include stated impact or owner if given.
   - **Open Questions & Deferred Topics:** Unanswered questions, unapproved proposals, and topics explicitly tabled for later.
4. **Format Output:**
   - Follow `assets/handoff-template.md` verbatim in section order and markdown structure.
   - Keep bullet points scannable (1–2 lines each) and avoid corporate fluff.
5. **Run Self-Check:**
   - Verify every item against `references/quality-checklist.md`.
   - If running in a workspace with terminal access and saving to a file, optionally verify structure with:
     `python3 scripts/validate_handoff.py <path-to-handoff.md>`

## Output Schema

```markdown
# Meeting Handoff: <Concise Meeting Title>

- **Date:** <YYYY-MM-DD or [Not specified]>
- **Participants:** <Comma-separated names/roles, or [Not specified]>
- **Source Context:** <1-sentence factual summary of what the notes cover>

## Key Decisions
- **Confirmed:** <Explicitly agreed decision> — *Rationale:* <reason if stated, or [Not specified]>

## Action Items
| Task | Owner | Due Date | Status / Notes |
| --- | --- | --- | --- |
| <Specific actionable task> | <Name or [Unassigned]> | <Date or [TBD]> | <Context, dependency, or New> |

## Blockers & Risks
- **[Blocker]:** <Active impediment> — *Impact / Owner:* <details or [Unassigned]>
- **[Risk]:** <Potential future issue> — *Impact / Owner:* <details or [Unassigned]>

## Open Questions & Deferred Topics
- <Unresolved question, tentative proposal, or parked topic> — *Follow-up:* <owner/timing if stated, or [Needs owner]>
```
