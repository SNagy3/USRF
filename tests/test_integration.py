import numpy as np
import pytest
from usrf.geometry import evaluate,synthetic_signature
@pytest.mark.parametrize("model,u",[("schwarzschild",0.),("hayward",.5),("bardeen",.5),("dymnikova",.9),("simpson_visser",1.5),("reissner_nordstrom",.7)])
def test_consistency(model,u):
    r=evaluate(model,u)
    assert r["origin"]=="computed_geometry"
    assert max(v for k,v in r["consistency"].items() if k.startswith("delta_"))<1e-6
def test_anchor():
    r=evaluate("schwarzschild",0.)
    assert r["exterior"]["K_norm"]==pytest.approx(1)
    assert r["interior"]["C_norm"]==pytest.approx(1)
    with pytest.raises(ValueError):evaluate("schwarzschild",.1)
def test_synthetic_schema():
    r=synthetic_signature("hayward",.5)
    assert r["observed"] is False and "C_norm" not in r
def test_catalog():
    import pandas as pd
    a=pd.read_csv("catalog/mass_estimates.csv");b=pd.read_csv("catalog/constraints.csv")
    assert len(a)==10 and len(b)==6 and a.spin_a.isna().all()
    assert a.source.str.startswith("https://").all() and b.source.str.startswith("https://").all()
