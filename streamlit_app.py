"""Streamlit Cloud entrypoint.

The main app lives in app/streamlit_app.py so local project code stays organized,
while Streamlit Cloud can use this root-level file as a simple entrypoint.
"""

from pathlib import Path
import runpy


APP_PATH = Path(__file__).parent / "app" / "streamlit_app.py"
runpy.run_path(str(APP_PATH), run_name="__main__")
