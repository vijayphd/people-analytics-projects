"""Smoke test: the app runs without errors in both tabs.  python app/test_app.py"""
from pathlib import Path

from streamlit.testing.v1 import AppTest

at = AppTest.from_file(str(Path(__file__).parent / "streamlit_app.py"), default_timeout=60).run()
assert not at.exception, at.exception
at.selectbox[1].select("IT").run()  # pay-equity department filter
assert not at.exception, at.exception
print("ok:", [m.label for m in at.metric])
