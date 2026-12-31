# Cricket League Scorekeeper: Build aur Install Guide

## A. Installer banana (Windows PC, sirf ek dafa)
1. Python 3.11 (64-bit) install karein. Pehli screen par **Add python.exe to PATH** tick karein; **tcl/tk** option on rehne dein.
2. Inno Setup 6.3 ya newer install karein (jrsoftware.org).
3. ZIP ko **Extract All** karein. ZIP ke andar se direct run na karein.
4. `CricketScoreKeeper\installer\build_windows.bat` double-click karein. Internet chahiye.
5. Aakhir mein `DONE` aaye to file yahan hogi: `CricketScoreKeeper\installer_output\CricketScorekeeperSetup.exe`

## B. App install karna
1. `CricketScorekeeperSetup.exe` double-click karein.
2. SmartScreen warning aaye (file signed nahin hai) to, apni hi banayi hui file ke liye, **More info > Run anyway**.
3. Admin prompt par **Yes** karein.
4. Folder confirm karein, desktop shortcut chahiye to tick rehne dein, **Next > Install > Finish**.
5. Start Menu se **Cricket League Scorekeeper** kholein.

## C. Check karein
- Naya match banayein, delivery record karein, match complete karein.
- App band karke dobara kholein: Match History mein record hona chahiye.
- Data yahan save hota hai: `%APPDATA%\CricketScoreKeeper\v3` (`matches.csv`, `players.csv`, `innings.csv`, `deliveries.csv`)

## D. Uninstall
Settings > Apps > Installed apps > Cricket League Scorekeeper > Uninstall.
