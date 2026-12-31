# Windows Release Checklist

Complete this checklist on the actual target Windows computer after generating `CricketScorekeeperSetup_V3.exe`.

- [ ] Run the Windows build and confirm `dist/CricketScorekeeper/CricketScorekeeper.exe` exists.
- [ ] Compile `installer/CricketScorekeeper.iss` and confirm `installer_output/CricketScorekeeperSetup_V3.exe` exists.
- [ ] Install using the generated setup file; confirm the selected install directory and Start Menu shortcut.
- [ ] Launch the application from the installed shortcut (not from the source folder).
- [ ] Create a test match and register two squads.
- [ ] Record legal deliveries, a wide, a no-ball, a wicket and an over boundary; verify runs, wickets and legal-ball count.
- [ ] Confirm run rate is not displayed until the first legal delivery.
- [ ] Complete the match and confirm the result is saved.
- [ ] Close and reopen the application; confirm match history remains available.
- [ ] Open match details; search a match; edit metadata; delete a disposable test match after confirmation.
- [ ] Filter analytics; verify Pandas grouped totals and NumPy median/90th percentile against a hand calculation.
- [ ] Select a match and innings; confirm the cumulative-runs-by-over chart updates.
- [ ] Export filtered CSV and confirm it matches the selected filters.
- [ ] Uninstall using Windows Apps/Installed Apps; confirm the app is removed.
- [ ] Decide and document whether local match data is intentionally retained after uninstall.
- [ ] Repeat launch and persistence checks on a second Windows account/computer if available.

Record the Windows version, build date, installer filename, test computer, screenshots and each actual result in the final report. Do not tick an item based only on source-code inspection.
