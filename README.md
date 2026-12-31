# Cricket League Scorekeeper — V3

A local, offline Tkinter desktop scorekeeper built with Python. V3 connects match setup, squad registration, delivery entry, innings progression, match results, local JSON persistence, match history and CSV export.

## Run

Requires Python 3.10 or newer. From the project root:

```bash
python main.py
```

No third-party packages are required for the core application. Tkinter is included with standard Windows Python installations (select Tcl/Tk support when installing Python).

## Workflow

1. Create a match: enter two distinct teams, choose T20 International, ODI International, Test or Custom Overs, select squad size, toss winner and decision.
2. Register each player and role for both squads. Player names must be unique within a match.
3. Record deliveries: batter runs, extras, bowler, optional wicket, dismissal and dismissed batter. Wide/no-ball deliveries do not consume a legal ball; bye/leg-bye deliveries do.
4. Continue innings. Limited-overs formats use two innings and automatically end the chase when the target is reached. Test format creates four innings in alternating team order and automatically ends a successful fourth-innings chase. Overs are optional for Test.
5. Review the result. Completed matches are stored in `data/matches.json`.
6. Open Match History or Analytics. Export the saved innings summary to CSV.

## Cricket-rule scope and known limitations

- Runs and extras are entered separately; the extras field is the total extras for that delivery and includes the penalty for a wide/no-ball. For a wide, completed runs for strike rotation are `extras - 1`; for a no-ball, only batter runs rotate strike; bye/leg-bye runs rotate strike normally.
- The current interface supports Bowled, Caught, LBW, Run out, Stumped and Hit wicket. It enforces basic wide/no-ball dismissal restrictions but is not a complete Laws-of-Cricket adjudication engine.
- Test matches support four innings, optional overs and a basic fourth-innings target/result calculation. Follow-on decisions, declarations, innings forfeiture, time/weather draw logic, penalty runs and detailed scorecards are not implemented.
- Bowling changes are selected by the scorekeeper; bowler spell limits and over-by-over bowling statistics are not enforced.
- The app is intended for a single local matchkeeper. It does not provide multi-user/network synchronisation or database encryption.
- Manual early innings completion is available. Undo restores the immediately previous delivery in the active innings session.

## Data and reports

- Persistent match records: `%APPDATA%/CricketScoreKeeper/matches.json` on Windows (created automatically); Linux/macOS uses the user's local data directory.
- CSV export: Analytics & Reports → Export Match Data CSV.
- Do not store sensitive personal information in the demo application.

## Tests

Run:

```bash
python -m unittest discover -s tests -v
python -m compileall -q main.py src tests
```

A GUI visual test must be performed on the target Windows computer. Automated model/service tests do not prove visual layout, installer behaviour or every possible real-world cricket edge case.

## Windows packaging

1. On Windows, run `build_windows.bat` from the project root. This creates `dist/CricketScorekeeper/CricketScorekeeper.exe` using PyInstaller.
2. Install Inno Setup, open `installer/CricketScorekeeper.iss`, and compile it to create `installer_output/CricketScorekeeperSetup_V3.exe`.
3. Test the installer on a clean Windows account or second computer. The installer is a build recipe only; no V3 installer binary is included or claimed as tested.

## Project documentation

- `docs/drafts/V2_Dated_Draft_2026-12-31.md`
- `docs/drafts/V3_Dated_Draft_2026-12-31.md`
- `docs/AI_ASSISTANCE_LOG_V3.md`
- `docs/VERSION_HISTORY.md`
