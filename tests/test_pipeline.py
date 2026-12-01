import os
import subprocess
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from amrtargets.data.load import synthetic_panel
from amrtargets.evaluation.forecast import log_score
from amrtargets.models.models import MODELS, elogit, expit
from amrtargets.preprocessing.panel import DEV_END, add_exposure_terms, build_panel
from amrtargets.statistics.association import fit_assoc, scenario_change


def test_lags_use_only_past_years():
    cons = pd.DataFrame({"country": "A", "year": range(2005, 2012), "ddd": [10, 11, 12, 13, 14, 15, 16]})
    x = add_exposure_terms(cons).set_index("year")
    assert np.isclose(x.loc[2008, "x_l1"], np.log(12))
    assert np.isclose(x.loc[2008, "x_l2"], np.log(11))
    assert np.isclose(x.loc[2008, "x_f1"], np.log(14))  # leads exist only for the placebo test


def test_gap_breaks_lags():
    cons = pd.DataFrame({"country": "A", "year": [2005, 2006, 2008, 2009], "ddd": [10, 11, 12, 13]})
    x = add_exposure_terms(cons).set_index("year")
    assert np.isnan(x.loc[2008, "x_l1"])  # 2007 missing -> no carried lag
    assert np.isnan(x.loc[2009, "x_l2"])


def test_partial_sums_reconstruct_level():
    cons = pd.DataFrame({"country": "A", "year": range(2005, 2012), "ddd": [10, 12, 9, 9, 11, 8, 13]})
    x = add_exposure_terms(cons)
    assert np.allclose(x["x0"] + x["xpos"] + x["xneg"], x["x"])
    assert (x["xpos"] >= 0).all() and (x["xneg"] <= 0).all()


def test_dev_test_split_disjoint_and_ordered():
    e, c = synthetic_panel(n_countries=6)
    p, flow = build_panel(e, c)
    assert p.loc[p.period == "dev", "year"].max() <= DEV_END < p.loc[p.period == "test", "year"].min()
    assert flow["after_complete_lags"] <= flow["after_merge_consumption"] <= flow["after_min_isolates"]


def test_estimator_recovers_truth_on_average():
    est = []
    for seed in range(4):
        e, c = synthetic_panel(n_countries=40, seed=seed)
        p, _ = build_panel(e, c)
        est.append(fit_assoc(p[p.pair == "3GCREC"])["beta_cum"]["est"])
    assert abs(np.mean(est) - 0.5) < 0.15


def test_scenario_sign_and_zero_change():
    e, c = synthetic_panel(n_countries=10, seed=1)
    p, _ = build_panel(e, c)
    st = fit_assoc(p[p.pair == "MRSA"])["_state"]
    eu0, _ = scenario_change(st, p[p.pair == "MRSA"], cons_change=0.0)
    eu, _ = scenario_change(st, p[p.pair == "MRSA"], cons_change=-0.2)
    assert abs(eu0) < 1e-9
    assert eu < 0  # positive association -> lower consumption, lower resistance


def test_models_deterministic():
    e, c = synthetic_panel(n_countries=6, seed=2)
    p, _ = build_panel(e, c)
    pp = p[p.pair == "CRKP"]
    tr, te = pp[pp.year <= 2015], pp[(pp.year > 2015) & (pp.year <= 2017)]
    for name, cfg in [("M1", {"window": 5, "phi": 1.0}), ("M4", {"learning_rate": 0.1, "max_depth": 2, "max_iter": 50,
                                                                    "min_samples_leaf": 10, "l2_regularization": 0.0})]:
        fit, pred = MODELS[name]
        a = pred(fit(tr, cfg), te)
        b = pred(fit(tr, cfg), te)
        assert np.allclose(a, b)


def test_metrics():
    assert np.isclose(expit(elogit(50, 100)), 0.5)
    ls_good = log_score(50, 100, 0.0, 0.1)
    ls_bad = log_score(50, 100, 2.0, 0.1)
    assert ls_good > ls_bad


def test_release_refused_without_reason():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "run_all.py"), "--mode", "quick", "--only", "release_test"],
                         capture_output=True, text=True, cwd=ROOT)
    assert "REFUSED" in out.stdout
