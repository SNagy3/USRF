from pathlib import Path
import pytest
pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest
APP=Path(__file__).resolve().parents[1]/"observatory/app.py"
@pytest.mark.parametrize("panel",["Exterior","Optics","Interior","Inverse","Identifiability","Evidence","Catalog","Review"])
def test_panel(panel):
    a=AppTest.from_file(str(APP),default_timeout=45).run()
    a.sidebar.radio[0].set_value(panel).run()
    assert not a.exception
def test_trace():
    a=AppTest.from_file(str(APP),default_timeout=45).run()
    a.sidebar.radio[0].set_value("Optics").run()
    a.button[0].click().run()
    assert not a.exception and len(a.dataframe)>0
