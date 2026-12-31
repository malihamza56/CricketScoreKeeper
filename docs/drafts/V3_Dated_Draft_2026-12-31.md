# V3 Dated Draft — 31 December 2026

**Project:** Cricket League Scorekeeper  
**Version goal:** Connected local desktop scoring workflow.

## V3 implementation in this snapshot
- Canonical `Delivery` model (`src/models/delivery.py`); legacy misspelled import retained through `src/models/delievery.py` compatibility shim.
- Innings state tracks batting order, legal balls, wickets, available batters, deliveries and completion.
- Scoring service applies delivery totals, legal-ball counting, strike rotation, over-end rotation, wicket replacement and basic wide/no-ball dismissal restrictions.
- Match setup and player registration remain connected to the V2 services.
- Tkinter GUI now provides match setup, player registration, live delivery recording, innings transitions, result screen, history and analytics/export screen.
- Limited-overs match result and four-innings Test workflow with automatic chase-target completion and a basic fourth-innings target calculation.
- JSON repository saves completed match records under the user's application-data directory; CSV export is available from Analytics & Reports.
- Unit tests cover setup, legal/illegal deliveries, strike rotation, wicket handling, results and repository round-trip.

## Known limitations
- Not a full Laws-of-Cricket engine. Rare dismissal/run-out crossing edge cases and penalty-run rules are not modelled.
- Test follow-on, declarations, innings forfeiture and time/weather draw adjudication are not implemented.
- No bowling spell limits, detailed batting/bowling figures, scorecard editing or multi-user support.
- A manual GUI walkthrough on the target Windows computer and a fresh installer build remain required before release.

## AI assistance disclosure
AI assistance was used to draft/refine V3 models, service logic, the Tkinter integration, tests and documentation. The project contains student-authored/edited components as well; authorship should be described file-by-file using the actual work history. The student must review the implementation, make their own changes, run the tests and be prepared to explain all submitted code. This log does not claim the AI contribution is below any course threshold.

## Verification record
Automated tests and compilation results are recorded in `docs/V3_TEST_REPORT.md`. GUI interaction, Windows packaging and installer tests must be recorded only after they are performed on the target machine.
