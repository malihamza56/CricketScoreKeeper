# Cricket League Scorekeeper — V2

A Python desktop application built with Tkinter. V2 integrates the match and player models with the GUI through service classes.

## Run

1. Use Python 3.10 or later.
2. Open a terminal in this project folder.
3. Run `python main.py`.

Tkinter is included with standard Windows Python installations.

## Working in V2

- Dashboard and navigation between the existing application screens.
- Match setup with two distinct team names.
- T20 International (20 overs), ODI International (50 overs), Test (overs optional), and Custom Overs.
- Toss winner and Bat/Bowl decision stored on the Match model.
- Select 2–15 players per team.
- Register each player's name and role (Batter, Bowler, All-rounder, Wicketkeeper).
- Validation for missing names, duplicate names, invalid teams, roles and overs.
- Match preview uses the registered player objects.

## Not implemented in V2

Live delivery recording and score calculations, strike rotation, innings progression, match persistence/history, analytics calculations and CSV report export remain future development work. The corresponding screens are retained as previews and should not be described as completed features.

## Project structure

- `src/models/`: Player and Match data models.
- `src/services/`: match setup and player registration logic.
- `src/ui/`: Tkinter application and screen manager.
- `src/configs/`: theme constants and application configuration.
- `drafts/`: dated V1 source draft.
- `docs/`: version history and AI assistance disclosure.

## Basic checks

Run the model/service smoke tests from the project root:

```bash
python match_setup_test.py
python match_test.py
python reg_test.py
```

Python syntax compilation can be checked with `python -m compileall main.py src`. A GUI visual test still needs to be performed on a Windows desktop.
