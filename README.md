# Cricket League Scorekeeper — V3

A Windows-oriented, offline Tkinter desktop application for recording cricket matches, tracking innings and reviewing saved match data.

## Main workflow

1. Create a match with two different teams, format, squad size and toss details.
2. Register players and roles for both teams.
3. Record each delivery with batter runs, extras, bowler and optional wicket information.
4. Track legal balls, overs, score, wickets and run rate. Wides and no-balls do not count as legal balls.
5. Continue through two limited-overs innings or four Test innings (overs are optional for Test).
6. Save and view completed match scorecards in Match History.
7. Search saved records, edit team labels/format or delete a record after confirmation.
8. Filter innings in Analytics, review Pandas grouped statistics and NumPy median/90th percentile, view a cumulative-runs-by-over Matplotlib chart and export the filtered rows to CSV.

## Run from source

Requires Python 3.10+ and Tcl/Tk support. From the project root:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Automated checks

```bash
python -m unittest discover -s tests -v
python -m compileall -q main.py src tests
```

## Data storage

Match records are stored as CSV files (`matches.csv`, `players.csv`, `innings.csv`, `deliveries.csv`) in `%APPDATA%/CricketScoreKeeper/v3` on Windows. On Linux/macOS the application uses the user's XDG local data directory. Close these files in Excel before saving, editing or deleting a match. The filtered CSV report is created at the location selected by the user.

## Windows desktop installer

The repository includes a reproducible Windows build process:

1. On Windows, run `installer\build_windows.bat` from the project root (or double-click it inside `installer`) to install dependencies, run checks and build `dist/CricketScorekeeper/CricketScorekeeper.exe`.
2. With Inno Setup 6.3 or newer installed, the same script also compiles `installer/CricketScorekeeper.iss`.
3. The setup file is written to `installer_output/CricketScorekeeperSetup.exe`.

A GitHub Actions workflow is also provided at `.github/workflows/windows-build.yml`. Run it manually using **Actions → Build Windows Desktop Installer → Run workflow**, or push a `v*` tag. Download the generated installer from the workflow artifact. The current development environment is Linux, so a Windows `.exe` installer cannot be built or interactively tested here. Do not treat the installer as verified until the Windows workflow/build and an actual installation test succeed.

## Implemented scope and limitations

- The application provides local single-user matchkeeping; it does not provide network synchronisation.
- Test matches use four innings, optional overs and a basic fourth-innings target/result. Follow-on, declarations, innings forfeiture, time/weather draw logic and penalty-run administration are not implemented.
- Bowling spell limits and detailed bowling figures are not enforced.
- This is a scoring aid, not a complete Laws-of-Cricket adjudication engine. The scorer remains responsible for correct delivery and dismissal input.
- Match editing currently changes saved team labels and format metadata; it does not rewrite historical delivery events. Delete is permanent after confirmation.
- GUI visual layout and installer behaviour must be checked on the target Windows machine.

## Project documentation

- `docs/Cricket_League_Scorekeeper_V3_Report.docx` — editable technical report.

- `docs/V3_TEST_REPORT.md` — actual automated checks and outstanding manual checks.
- `docs/AI_ASSISTANCE_LOG_V3.md` — AI-assisted work disclosure template/log.
- `docs/VERSION_HISTORY.md` — version history.
- `docs/drafts/` — dated V2 and V3 development drafts.
