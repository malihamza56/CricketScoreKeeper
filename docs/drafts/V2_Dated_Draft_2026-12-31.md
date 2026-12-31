# V2 Dated Draft — 31 December 2026

**Project:** Cricket League Scorekeeper  
**Snapshot purpose:** Preserve the V2 state before V3 integration. The original V2 source tree is retained under `drafts/2026-12-31_v2/source_snapshot/`.

## Implemented in V2
- Existing Tkinter dashboard and navigation shell.
- Match setup form connected to `MatchSetupService`.
- Team-name validation and format/overs validation for T20 International, ODI International, Test and Custom Overs.
- Toss winner and decision stored in the `Match` model.
- Player registration connected to `PlayerRegistrationService`, including player roles and duplicate-name validation.
- Test overs field remains enabled and optional.

## Not implemented in V2
- Delivery processing and live score calculation.
- Innings progression and match result calculation.
- Local match persistence, usable match history and analytics export.

## Verification status
The existing smoke-test scripts are `match_setup_test.py`, `match_test.py` and `reg_test.py`. They are example scripts rather than a comprehensive automated suite. Do not treat GUI navigation or Windows visual testing as verified by this draft unless separately tested and recorded.

## AI assistance disclosure
The V1 Tkinter shell/navigation and portions of the V2 service-layer implementation were generated or revised with AI assistance. The student supplied and/or edited project files and should retain their own prompt history and explain the code in viva. This snapshot is a historical record, not a claim that all V2 code was independently authored.
