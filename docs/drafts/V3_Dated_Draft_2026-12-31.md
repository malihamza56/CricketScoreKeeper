# V3 Dated Draft — 31 December 2026

**Project:** Cricket League Scorekeeper  
**Version goal:** Connected desktop scoring, match history, analysis and reporting.

## Implemented in this source snapshot

- Tkinter desktop interface for dashboard, match setup, player registration, live scoring, result, history and analytics.
- Delivery model and scoring service for runs, extras, legal-ball count, strike rotation, over-end rotation and basic wicket restrictions.
- Limited-overs two-innings workflow and four-innings Test workflow with optional Test overs and basic fourth-innings target/result calculation.
- Local SQLite match repository with stable match IDs, search, details view, metadata edit and confirmed delete.
- Pandas-based innings table, filters and grouping by format.
- NumPy mean, median and 90th-percentile calculations.
- Matplotlib cumulative-runs-by-over chart and CSV export of the filtered innings table.
- Automated tests for scoring, results, persistence, analytics and cumulative chart data.
- Windows PyInstaller and Inno Setup build configuration plus a GitHub Actions workflow.

## Known limitations

- Test follow-on, declarations, innings forfeiture, time/weather draw logic and penalty-run administration are not implemented.
- Bowling spell limits and detailed bowling figures are not enforced.
- The application is not a complete Laws-of-Cricket adjudication engine.
- The Windows `.exe` installer has not been built or tested in the Linux development environment. Target-Windows visual, end-to-end, installation and uninstallation checks remain outstanding.

## AI assistance disclosure

AI assistance was used in refining the Tkinter workflow, adding analytics/reporting and repository operations, writing tests, and preparing documentation/build scripts. See `docs/AI_ASSISTANCE_LOG_V3.md` for the file-level summary. The student must review and understand the submitted source and update the disclosure with any further assistance or independent changes.

## Verification

See `docs/V3_TEST_REPORT.md`. The recorded automated test suite contains 15 passing tests. Tkinter screen startup and sample-data chart rendering were also checked under Xvfb. These checks do not establish Windows installer verification.
