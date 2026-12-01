# Resume protocol
This repository is an autonomous AMR research project driven by MASTER_PROMPT.md.
On ANY new session, or when the user says "continue":
1. Run Part C.0 of MASTER_PROMPT.md: fetch ALL branches, find the most advanced
   STATE/state.json on any branch, merge it into the current branch.
2. Read MASTER_PROMPT.md fully (it is the authority, including Part B2 biosafety).
3. Read STATE/state.json, then STATE/HANDOFF.md, then the last 30 lines of STATE/LOG.md.
4. Recreate the environment (C.6): install requirements, re-download data with checksums.
5. Run `python scripts/verify_state.py` to check that files claimed done exist.
6. Resume at state.json["next_action"]. Do not redo completed steps unless verify_state fails.
7. Follow the commit discipline in MASTER_PROMPT.md Part C at all times.
Never ask the user what to do next unless HANDOFF.md lists a HUMAN BLOCKER.

# Model routing (user request: save tokens)
- Mechanical work (bulk API fetching, date scraping, CSV filling, citation checks): delegate to
  subagents with model "haiku" or "sonnet".
- Independent adversarial reviews (Part J) and benchmark scoring (E.6.3): fresh subagents,
  model "sonnet" by default; "opus" for R2 novelty, R3 statistics, R11 final rejector.
- Design decisions, pre-registration, final writing: main session.

# Environment
- Cloud environment "fyp_2" allows literature APIs (Crossref, PubMed eutils, OpenAlex,
  Europe PMC) and public surveillance hosts (ECDC, WHO GHO, CDC, Zenodo, OWID...).
- Auto-resume: a scheduled task fires "continue" into the session periodically (see HANDOFF.md).
