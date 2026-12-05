"""Skip tests that need a live local model unless explicitly enabled.

CI runs `pytest -m "not live_model"` and does not set CLERK_EVAL_LIVE_MODEL.
Nothing in the default suite calls Ollama.
"""

import os

import pytest


def pytest_collection_modifyitems(config, items):
    if os.environ.get("CLERK_EVAL_LIVE_MODEL") == "1":
        return
    skip = pytest.mark.skip(
        reason="Needs a local Ollama model. Set CLERK_EVAL_LIVE_MODEL=1 to run. CI does not run these."
    )
    for item in items:
        if "live_model" in item.keywords:
            item.add_marker(skip)
