# Copilot Workspace Instructions — Shopify SupplyMaster

## Session Start Protocol

At the beginning of every new chat session in this workspace, do the following automatically before responding to any user request:

1. Read `Observations/AI-Task-Log.md` and identify the most recently completed task entry.
2. Read the most recent session archive file in `Observations/` (files named `SM-Session-Archive-YYYY-MM-DD.md`, pick the latest date).
3. Deliver a brief opening recap in this format:

---

**Last Session Recap**
- **Date:** [date of last session]
- **Tasks completed:** [one line per completed task from the log]
- **Key artifacts created/updated:** [file names only, no paths]
- **Carry-forward items:** [open actions or next steps from the archive]

---

Keep the recap to 5-10 lines maximum. Then ask: "Ready to continue. What would you like to work on?"

---

## Standing Rules (Always Active)

1. Read `PERSISTENT-REQUIREMENTS.md` at session start for OBS: logging conventions and file-write rules.
2. When the user submits a message beginning with `OBS:`, follow the observation logging protocol defined in `PERSISTENT-REQUIREMENTS.md`.
3. **File write method:** Do NOT use `write_to_file` or `replace_in_file` for appending to log files. Use PowerShell `Add-Content` via terminal instead. Creating new files with `create_file` is fine.
4. Production imports must use pre-decorated Torrey Pines C&B SKUs only — never standard undecorated SKUs.
5. Keep products hidden (no sales channel assignment) until QA pass is confirmed.
6. Do not alter SKU values via Liquid modifiers.

---

## Key Reference Files

| Purpose | File |
|---|---|
| Project overview | `SupplyMaster Docs/Project-Overview-SupplyMaster-CutterBuck.md` |
| Task log | `Observations/AI-Task-Log.md` |
| Observations log | `Observations/SupplyMaster-Observations-Log.md` |
| PO field map | `SupplyMaster Docs/PromoStandards-PO-Field-Map.md` |
| Troubleshooting checklist | `SupplyMaster Docs/PromoStandards-Order-Troubleshooting-Checklist.md` |
| Automation master spec | `SupplyMaster Docs/CB-to-SA Automation Master Spec (SupplyMaster).md` |
| Execution checklist | `SupplyMaster Docs/CB-to-SA One-Session Execution Checklist.md` |
