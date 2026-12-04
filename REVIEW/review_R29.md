# Review R29 (round C3): integrity, ethics and biosafety audit

## Summary
The paper tests whether within-country links between total antibiotic consumption and resistance in 20 EU/EEA countries (2005-2019) are strong enough for a 20% consumption cut to meet the EU 2030 resistance targets. It derives a required coefficient (beta*) after the main results and compares it with a protocol model, many alternative specifications, held-out forecasts and a pandemic comparison. It concludes that the data neither support nor reliably exclude the expectation.

## What I checked and found sound
- Test-access log (11 rows) matches Section 2.10's description; each logged run maps to an amendment (A1, A2.6, A3, A9, A12, A14) and the retrospective row is labelled. Release-run commit 8e1980a exists.
- Commit order for A7-A14: every amendment commit precedes its code commit, run and results commit (git log output in issue R29-4). A7, A10, A11, A13 and the A14.1-5 parts read development data only (run_all.py filters period == "dev"); A9, A12, A14.6 call log_test_access.
- Seeds: 20261201-20261209 in code match the amendments; the undeclared seed 20261203 and the two-seed M4 deviation are disclosed.
- All protocol analyses I looked for (lags 0-1/0-4, level exposure, class-specific, GDP, trends, 2011 start, 100-isolate threshold, leave-one-out, placebo leads, permutation, asymmetry, M0-M6 with coverage and log score, GLASS and its holdout, scenarios S2/S3) appear in the text or Tables S1-S5. Spot-checked numbers (permutation p 0.019/0.027/0.37/0.06, A13 6/8, A14 SD 0.062 and +1.13/+1.04) match results/.
- Citations: 30+ DOIs resolved on api.crossref.org with matching title, first author, year, volume and pages (no failed or invented DOI). Abstracts via OpenAlex support refs 14, 15, 20, 25 (partly), 44 and 6.
- No secrets, restricted datasets or person-level data in git; raw data are git-ignored. No biosafety boundary issue. Small-cell risk is nil (ECDC-published national aggregates).

## Issues
1. MAJOR. Pandemic window chosen after the 2019-2024 held-out descriptive result was seen, and it drives the abstract's contrast with the primary result; only one window is reported.
2. MAJOR. AI statement and 2.1 say AI was used "under the authors' supervision" and omit the agent's role in topic choice, protocol, amendments and interpretation; no model names.
3. MODERATE. Methods 2.1 says twelve amendments (A1-A12); the protocol has A1-A14. The author checklist says 8 log entries; the log has 11.
4. MODERATE. Amendment headers say "before code is written" but code followed in 18-60 s; A2 ran 39 s after its amendment with uncommitted code; the timeline rests on AI-generated commit clocks in a repository that is not yet public.
5. MODERATE. Claim-versus-source drift for [26] (Jeffrey) and [45] (Meschiari); verification file checks metadata only; [25] numbers unverified by me (full text unreachable).
6. MODERATE. GLASS panel committed under MIT with no data licence; WHO terms unconfirmed.
7. MINOR. Access log lacks status and years-read columns; Fig 5 reads held-out outcomes without an entry.
8. MINOR. Similarity check is abstract-only.
9. MINOR. Author-only placeholders (single item).

## Scores (1-10)
Novelty 6; rigour 6; statistics 6; reproducibility 8; clarity 6; journal fit 7. Integrity disclosure is strong on the whole, with the gaps above.

## Recommendation
Major revision. No FATAL integrity finding: I found no fabricated result, hidden access to locked data, or invented citation. Issues 1 and 2 must be fixed before submission.
