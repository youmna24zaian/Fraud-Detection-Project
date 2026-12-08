"""Smoke-test every Streamlit page using a lightweight Streamlit API stub.

This checks page-script execution and widget-dependent branches without a browser.
It is not a replacement for a real Streamlit browser/AppTest session.
"""
import runpy
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class Dummy:
    def __init__(self, module=None):
        self.module = module
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def __getattr__(self, name):
        return lambda *args, **kwargs: None


class FakeStreamlit(types.ModuleType):
    def __init__(self, page, traffic, attacks, models, include_normal):
        super().__init__("streamlit")
        self.sidebar = Dummy(self)
        self._page = page
        self._traffic = traffic
        self._attacks = attacks
        self._models = models
        self._include_normal = include_normal
    def set_page_config(self, *a, **k): pass
    def markdown(self, *a, **k): pass
    def write(self, *a, **k): pass
    def caption(self, *a, **k): pass
    def subheader(self, *a, **k): pass
    def title(self, *a, **k): pass
    def info(self, *a, **k): pass
    def warning(self, *a, **k): pass
    def success(self, *a, **k): pass
    def metric(self, *a, **k): pass
    def dataframe(self, *a, **k): pass
    def plotly_chart(self, *a, **k): pass
    def selectbox(self, label, options, **kwargs): return options[0]
    def columns(self, spec):
        return [Dummy(self) for _ in range(spec if isinstance(spec, int) else len(spec))]
    def radio(self, label, options, index=0, **kwargs):
        if label == "WORKSPACE": return self._page
        if label == "Traffic type": return self._traffic
        return options[index]
    def multiselect(self, label, options, default=None, **kwargs):
        if label == "Attack class": return self._attacks
        if label == "Models to compare": return self._models
        return default or []
    def checkbox(self, label, value=False, **kwargs): return self._include_normal
    def expander(self, *a, **k): return Dummy(self)
    def divider(self, *a, **k): pass
    def __getattr__(self, name):
        # Handles st.write-like formatting helpers not needed for smoke testing.
        return lambda *a, **k: None


def run_case(page, traffic="All labeled traffic", attacks=None, models=None, include_normal=True):
    import pandas  # noqa: F401
    import plotly  # noqa: F401
    fake = FakeStreamlit(
        page,
        traffic,
        attacks if attacks is not None else ["Exploiting-FTP", "fuzzing", "MITM-ARP-Spoofing"],
        models if models is not None else ["Decision Tree", "Random Forest", "Logistic Regression", "Extra Trees"],
        include_normal,
    )
    old = sys.modules.get("streamlit")
    sys.modules["streamlit"] = fake
    try:
        runpy.run_path(str(ROOT / "app.py"), run_name=f"__dashboard_smoke_{page.replace(' ', '_')}__")
    finally:
        if old is None:
            sys.modules.pop("streamlit", None)
        else:
            sys.modules["streamlit"] = old


if __name__ == "__main__":
    pages = [
        "Executive Overview", "Dataset & Traffic", "Model Performance",
        "Error Analysis", "Methodology & Limits",
    ]
    cases = [(page, "All labeled traffic", None, None, True) for page in pages]
    cases += [
        ("Dataset & Traffic", "Normal only", [], [], True),
        ("Dataset & Traffic", "Attacks only", ["fuzzing"], [], False),
        ("Model Performance", "All labeled traffic", None, ["Decision Tree"], True),
        ("Error Analysis", "Attacks only", ["Exploiting-FTP"], None, False),
        ("Error Analysis", "All labeled traffic", [], None, False),
    ]
    for case in cases:
        run_case(*case)
        print("PASS |", case[0], "|", case[1], "|", "selected attacks:", case[2])
    print(f"{len(cases)} dashboard page/selection smoke scenarios passed")
