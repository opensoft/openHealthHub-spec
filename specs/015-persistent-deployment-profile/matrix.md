# Scenario evidence map

Each row follows the [ratified scenarios](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/specs/persistent-deployment-profile/spec.md) in order. The original planning column stays open as recorded. See the [final synthetic results](admission.md) and [execution history](evidence.md).

| ID | Scenario | Requirements | Tasks | Required evidence | Planning status |
|---|---|---|---|---|---|
| PD1.1 | Clean start | FR-001, SC-001 | T005–006 | Inventory verification and isolated startup | Open |
| PD1.2 | Boundary violation | FR-001, SC-001 | T005–006 | Inventory verification and isolated startup | Open |
| PD1.3 | Profile substitution | FR-001, SC-001 | T005–006 | Inventory verification and isolated startup | Open |
| PD2.1 | Correct rotation | FR-002, SC-001 | T005–006 | Independent custody and rotation decisions | Open |
| PD2.2 | Trust failure | FR-002, SC-001 | T005–006 | Independent custody and rotation decisions | Open |
| PD2.3 | Conflicting duties | FR-002, SC-001 | T005–006 | Independent custody and rotation decisions | Open |
| PD3.1 | Time and count independently exhausted | FR-003, FR-004, SC-002 | T007–008 | Real writer, restart, vote and witness histories | Open |
| PD3.2 | Authorized handoff | FR-003, FR-004, SC-002 | T007–008 | Real writer, restart, vote and witness histories | Open |
| PD3.3 | No implicit grant | FR-003, FR-004, SC-002 | T007–008 | Real writer, restart, vote and witness histories | Open |
| PD3.4 | Revocation races a delivery | FR-003, FR-004, SC-002 | T007–008 | Real writer, restart, vote and witness histories | Open |
| PD4.1 | End-to-end acceptance | FR-005, FR-006, SC-002 | T007–008 | Independent peer, receipt and fresh read histories | Open |
| PD4.2 | Lost or ambiguous receipt | FR-005, FR-006, SC-002 | T007–008 | Independent peer, receipt and fresh read histories | Open |
| PD4.3 | Explicit retry after established absence | FR-005, FR-006, SC-002 | T007–008 | Independent peer, receipt and fresh read histories | Open |
| PD4.4 | New review request | FR-005, FR-006, SC-002 | T007–008 | Independent peer, receipt and fresh read histories | Open |
| PD4.5 | Historical withdrawal | FR-005, FR-006, SC-002 | T007–008 | Independent peer, receipt and fresh read histories | Open |
| PD4.6 | Ineligible source or version | FR-005, FR-006, SC-002 | T007–008 | Independent peer, receipt and fresh read histories | Open |
| PD5.1 | Full day of measured work | FR-007, SC-003 | T009–010 | Three windows and 288 measured native intervals | Open |
| PD5.2 | No artificial endurance credit | FR-007, SC-003 | T009–010 | Reject gaps, replay, clock and evidence substitution | Open |
| PD5.3 | Shift change or loss of attendance | FR-007, SC-003 | T009–010 | Withdraw simulated authority and prove fencing and retirement | Open |
| PD5.4 | Feasible native cadence | FR-007, SC-003 | T009–010 | Twelve complete trial intervals, positive margin and two handoffs | Open |
| PD5.5 | Authority, clinical and clock isolation | FR-007, SC-002 | T007–010 | Generation, limits, consent, current binding and native effects | Open |
| PD5.6 | Automated alert, acknowledgement and escalation | FR-008, SC-004 | T011–012 | Independent incident delivery, primary and backup receipts | Open |
| PD5.7 | Automated independent pause and recovery | FR-009, SC-004 | T011–012 | Actual failure-to-pause clock and reconciled exclusive writer | Open |
| PD5.8 | Automated closure and disposal | FR-010, SC-003 | T009–010 | Oldest-copy deadlines and verified absence | Open |
| PD5.9 | Evidence cannot become human or site proof | FR-011, SC-005 | T013–014 | No real-day, attendance or site substitution | Open |
| PD6.1 | Unavailable dependency or missing samples | FR-008, SC-004 | T011–012 | Receiver samples, independent alerts and fencing | Open |
| PD6.2 | Stall and recovery | FR-008, SC-004 | T011–012 | Receiver samples, independent alerts and fencing | Open |
| PD6.3 | Independent stop and escalation | FR-008, SC-004 | T011–012 | Receiver samples, independent alerts and fencing | Open |
| PD7.1 | Timed cold recovery | FR-009, SC-004 | T011–012 | Timed cold restore and handback comparison | Open |
| PD7.2 | Time exceeded or proof missing | FR-009, SC-004 | T011–012 | Timed cold restore and handback comparison | Open |
| PD7.3 | Verified return or rollback | FR-009, SC-004 | T011–012 | Timed cold restore and handback comparison | Open |
| PD8.1 | Site policy gaps | FR-010, SC-003 | T009–010 | Policy matrix, marker and copy removal inventory | Open |
| PD8.2 | Turnover and abandoned removal | FR-010, SC-003 | T009–010 | Policy matrix, marker and copy removal inventory | Open |
| PD8.3 | Private marker and retention boundary | FR-010, SC-003 | T009–010 | Policy matrix, marker and copy removal inventory | Open |
| PD9.1 | Complete or substituted evidence | FR-011, FR-012, SC-005 | T013–017 | Reviewed candidate record and missing site decisions | Open |
| PD9.2 | External analysis unavailable | FR-011, FR-012, SC-005 | T013–017 | Reviewed candidate record and missing site decisions | Open |
| PD9.3 | Installation and activation remain separate | FR-011, FR-012, SC-005 | T013–017 | Reviewed candidate record and missing site decisions | Open |
