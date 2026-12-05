import importlib
import sys
import types
import unittest
from unittest.mock import MagicMock, patch


streamlit_stub = types.ModuleType("streamlit")
streamlit_stub.set_page_config = MagicMock()
streamlit_stub.warning = MagicMock()
streamlit_stub.expander = MagicMock(return_value=MagicMock())
streamlit_stub.code = MagicMock()
pipeline_stub = types.ModuleType("src.pipeline")
pipeline_stub.process_message = MagicMock()
with patch.dict(
    sys.modules,
    {"streamlit": streamlit_stub, "src.pipeline": pipeline_stub},
):
    app = importlib.import_module("app")


class AppGenerationErrorDisplayTests(unittest.TestCase):
    def test_friendly_error_and_diagnostic_are_shown_in_expander(self):
        result = {
            "generation_error": (
                "The LLM API returned HTTP status 403. Access denied."
            )
        }

        with patch.object(app.st, "warning") as warning:
            with patch.object(
                app.st, "expander", return_value=MagicMock()
            ) as expander:
                with patch.object(app.st, "code") as code:
                    app._render_generation_error(result)

        warning.assert_called_once_with(
            "We couldn't generate your professional message right now. "
            "Please try again; your original text is still here."
        )
        expander.assert_called_once_with("Technical details (debugging)")
        code.assert_called_once_with(
            result["generation_error"],
            language=None,
            wrap_lines=True,
        )

    def test_missing_diagnostic_keeps_friendly_error(self):
        with patch.object(app.st, "warning") as warning:
            with patch.object(app.st, "expander") as expander:
                app._render_generation_error({"generation_error": None})

        warning.assert_called_once()
        expander.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
