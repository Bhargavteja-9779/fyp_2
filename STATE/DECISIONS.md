# DECISIONS
## 2026-12-01T16:14:14Z D-001 Project identity
- Repo name fyp_2 -> N=2, project_id amr_2 (repo is not named amr_N; the trailing integer is used).
## 2026-12-01T16:14:14Z D-002 Network
- Alternatives: work offline (impossible: no literature/data), unrestricted network (too wide).
- Chosen: personal environment with an explicit allow-list of 20 research hosts.
## 2026-12-01T16:14:14Z D-003 Model routing
- Bulk/mechanical work to cheaper subagent models; reviews in fresh subagents; decisions in main session.
## 2026-12-01T16:24:27Z D-004 Target journal = Frontiers in Microbiology
- Alternatives: Front Public Health (3.80), Lancet ID (2.85, weak scope/high risk), IJID (Q1 unconfirmed), ASHE (Q3), IJMI (scope).
- Reason: highest weighted score 4.25; shortest measured median (61 d); Q1 confirmed by publisher page; 225 population-level AMR papers in 12 m.
- Risk: microbiology reviewers; mitigate by population-level framing in the AMR section.
## 2026-12-01T16:27:57Z D-005 Target journal changed to Frontiers in Public Health
- Trigger: D.6 guideline extraction found Front Microbiol AMR section "would not consider ... routine antimicrobial susceptibility or epidemiological prevalence studies that do not yield new biological insight" and "Computational predictions alone, without experimental validation, are not considered". Part B2 rules out the molecular insight that section wants.
- Front PH IDEP section explicitly invites population-level AMR, One Health AMR, and statistical/ML surveillance methods. Rescored: Front PH 4.10 > ASHE 3.40 (fails Q1) > Front Microbiol 3.05.
- Constraint flags: median 70 d meets <=90 but not the <=60 preference. Frontiers-wide policy requires independent validation for computational studies of public data -> design must include an independent external dataset.
