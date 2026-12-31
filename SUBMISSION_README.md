# Final Submission Package — Cricket League Scorekeeper V3

**Project ID:** 057  
**Course:** Advanced Programming Lab  
**Version:** 3.0.0  
**Package date:** 31 December 2026

## Included

- Complete Python/Tkinter application source.
- Match setup, player registration, live scoring, innings progression and match results.
- Local CSV persistence and Match History search/view/edit/delete.
- Pandas analysis, NumPy statistics, Matplotlib cumulative-runs-by-over chart and filtered CSV export.
- 16 automated tests and recorded GUI startup/sample workflow checks.
- Editable DOCX technical report, V1/V2/V3 dated drafts and AI assistance disclosure.
- PyInstaller + Inno Setup configuration, `installer/build_windows.bat` and a GitHub Actions Windows build workflow.

## Check results

- 16 automated tests: PASS.
- Python compilation: PASS.
- Tkinter dashboard, history and analytics startup under Xvfb: PASS.
- Sample-data analytics and chart rendering: PASS.
- GUI-driven 1-over match workflow and saved result: PASS.
- ZIP integrity: PASS.

## Windows installer status

This archive contains the source and reproducible Windows installer build configuration. It does **not** contain a prebuilt `CricketScorekeeperSetup.exe`: the current build environment is Linux, and a Windows installer must be built on Windows. Follow `README.md` or `docs/WINDOWS_RELEASE_CHECKLIST.md`. The Windows installation/uninstallation and second-computer checks are still outstanding.

## Before submitting

1. Build the Windows installer using `installer\build_windows.bat` or the GitHub Actions workflow.
2. Complete the Windows release checklist and record actual outcomes/screenshots.
3. Review all code and AI disclosure; be prepared to explain the implementation independently.
4. Include the generated installer alongside this source ZIP if the instructor requires a separate installer file.
