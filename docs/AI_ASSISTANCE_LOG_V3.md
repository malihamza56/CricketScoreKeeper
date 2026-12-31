# AI Assistance Log — V3

**Date:** 31 December 2026  
**Project:** Cricket League Scorekeeper

| Area / files | AI assistance | Student action / verification needed |
|---|---|---|
| `src/models/delivery.py`, `src/models/innings.py` | Drafting/refinement of delivery fields, validation and innings state transitions. | Review semantics and explain each field/method; compare with course requirements. |
| `src/services/scoring_service.py` | Drafting/refinement of legal-ball counting, extras, strike rotation and wicket integration. | Validate cricket edge cases; manually test on the target machine. |
| `src/services/match_result_service.py` | Drafting limited-overs and basic four-innings Test result logic. | Explain target calculation and limitations; verify with hand-worked examples. |
| `src/storage/repository.py` | Drafting JSON persistence. | Verify data location, recovery behaviour and saved record contents. |
| `src/ui/app.py` | AI-assisted integration of Tkinter screens with service/repository methods. | Perform full GUI walkthrough, improve layout if needed, and record actual results. |
| `tests/test_v3.py`, README and dated drafts | AI-assisted test/documentation drafting. | Run tests, add additional independent tests and keep this disclosure accurate. |

## Disclosure statement
AI assistance materially contributed to the V3 implementation. Do not state that AI use was under 50% unless the student's own task-by-task accounting supports that conclusion under the instructor's rubric. General explanations and code the student independently wrote should be distinguished from AI-generated or AI-revised code. Keep the prompts and changes available for review.
