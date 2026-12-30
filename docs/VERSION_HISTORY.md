# Version History

| Version | Date | Scope | Notes |
|---|---|---|---|
| V1 | 30 Dec 2026 | Tkinter UI and navigation draft | Screen layouts and UI navigation added. Business logic and data services remain unconnected. |

## Next iteration

V2 should be created as a new dated draft rather than overwriting the V1 snapshot. Record the exact changes and run the relevant manual tests before marking them as passed.


## V2 — 31 December 2026

- Connected the existing Tkinter match setup form to `MatchSetupService`.
- Connected toss winner and decision to the `Match` model.
- Connected player registration to `PlayerRegistrationService`.
- Added role selection for each registered player.
- Added support for the GUI's T20 International, ODI International, Test and Custom Overs labels in match validation.
- Test overs can be left blank; limited-overs formats require a positive whole-number limit.
- Live scoring, persistence, history and analytics remain preview-only.
