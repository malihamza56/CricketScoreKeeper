# V3 Automated Test Report — 31 December 2026

## Environment
- Automated checks executed in the supplied Python runtime.
- Tkinter window rendering was not visually exercised because this check was run without a Windows desktop session.

## Results

| Check | Result |
|---|---|
| Match setup: optional Test overs and Custom Overs | PASS |
| Duplicate team names rejected | PASS |
| Wide does not increment legal-ball count | PASS |
| Bye increments legal-ball count | PASS |
| Odd completed runs rotate strike | PASS |
| Six legal balls trigger end-of-over rotation | PASS |
| Wicket replacement | PASS |
| Wide cannot be manually marked as a legal ball | PASS |
| Innings completion at configured overs limit | PASS |
| Invalid Bowled dismissal on a wide rejected | PASS |
| Limited-overs result calculation | PASS |
| Automatic target completion helper | PASS (service-level target check) |
| Four-innings Test target/result calculation | PASS |
| JSON repository save/read round-trip | PASS |

**Automated unit tests:** 12 passed, 0 failed.  
**Python compilation:** `python -m compileall -q main.py src tests` completed successfully.

## Required manual verification before submission/release

1. Launch `python main.py` on the target Windows machine.
2. Create a T20 match and complete both innings, including wides, no-balls, byes, leg-byes and wickets.
3. Create a Custom Overs match and confirm the over limit stops the innings.
4. Create a Test match with blank overs and complete all four innings; verify the fourth-innings target and result.
5. Close and reopen the application; confirm Match History retains the completed match.
6. Export CSV and open it in Excel or LibreOffice.
7. Build and test the Windows installer separately. No installer executable is included or claimed as tested in this V3 source package.

Record the actual machine, date and outcome after each manual test. Do not mark pending checks as passed.
