import unittest
from unittest.mock import patch

from src import pipeline
from src.message_generator import MessageGenerationAPIError


EXAMPLES = [
    ("assignment_extension", "sir assignment submit krne ke liye extension chahiye"),
    ("assignment_extension", "Could I turn in the lab report on Monday instead?"),
    ("attendance_request", "Ma'am, my attendance for Tuesday is missing. Could you check it?"),
    ("attendance_request", "sir fever ki wajah se kal class attend nahi kar saka"),
    ("academic_clarification", "Could you explain the chain rule in today's lecture?"),
    ("academic_clarification", "Ma'am, quiz mein chapter 4 bhi included hai?"),
    ("academic_reply", "Thank you, Sir. I understand the feedback."),
    ("academic_reply", "jee maam main kal office hours mein aa jaunga"),
]

EXPECTED_RESULT_KEYS = {
    "original_message",
    "normalized_message",
    "predicted_intent",
    "confidence",
    "extracted_information",
    "generated_message",
    "review_required",
    "generation_error",
}


class PipelineTests(unittest.TestCase):
    def test_eight_examples_cover_all_intents_and_return_expected_structure(self):
        intents = [intent for intent, _ in EXAMPLES]
        self.assertEqual(len(EXAMPLES), 8)
        self.assertEqual(
            set(intents),
            {
                "assignment_extension",
                "attendance_request",
                "academic_clarification",
                "academic_reply",
            },
        )

        generated = "Dear Sir, thank you for your guidance."
        information = {"assignment_or_task": None}
        with (
            patch.object(
                pipeline,
                "predict_intent",
                side_effect=[(intent, 0.87) for intent, _ in EXAMPLES],
            ) as predict,
            patch.object(
                pipeline, "extract_information", return_value=information
            ) as extract,
            patch.object(
                pipeline,
                "generate_professional_message",
                return_value=generated,
            ) as generate,
        ):
            for intent, message in EXAMPLES:
                result = pipeline.process_message(message)
                self.assertEqual(set(result), EXPECTED_RESULT_KEYS)
                self.assertEqual(result["original_message"], message)
                self.assertEqual(result["normalized_message"], pipeline.normalize_text(message))
                self.assertEqual(result["predicted_intent"], intent)
                self.assertEqual(result["confidence"], 0.87)
                self.assertEqual(result["extracted_information"], information)
                self.assertEqual(result["generated_message"], generated)
                self.assertTrue(result["review_required"])
                self.assertIsNone(result["generation_error"])

        self.assertEqual(predict.call_count, len(EXAMPLES))
        self.assertEqual(extract.call_count, len(EXAMPLES))
        self.assertEqual(generate.call_count, len(EXAMPLES))

    def test_components_run_in_required_order(self):
        execution_order = []
        normalized = "Normalized input"
        information = {"reason_for_absence_or_delay": "fever"}

        def normalize(message):
            execution_order.append("normalize")
            return normalized

        def predict(message):
            execution_order.append("predict")
            return "attendance_request", 0.91

        def extract(message):
            execution_order.append("extract")
            return information

        def generate(original, normalized_message, intent, extracted):
            execution_order.append("generate")
            return "Generated message."

        with (
            patch.object(pipeline, "normalize_text", side_effect=normalize),
            patch.object(pipeline, "predict_intent", side_effect=predict),
            patch.object(pipeline, "extract_information", side_effect=extract),
            patch.object(
                pipeline, "generate_professional_message", side_effect=generate
            ),
        ):
            result = pipeline.process_message("Original input")

        self.assertEqual(
            execution_order, ["normalize", "predict", "extract", "generate"]
        )
        self.assertEqual(result["normalized_message"], normalized)
        self.assertEqual(result["generated_message"], "Generated message.")

    def test_empty_input_is_rejected(self):
        with patch.object(pipeline, "normalize_text") as normalize:
            with self.assertRaises(ValueError):
                pipeline.process_message("  ")
        normalize.assert_not_called()

    def test_non_string_input_is_rejected(self):
        with patch.object(pipeline, "normalize_text") as normalize:
            with self.assertRaises(TypeError):
                pipeline.process_message(None)
        normalize.assert_not_called()

    def test_generation_api_failure_returns_useful_error(self):
        with (
            patch.object(
                pipeline, "predict_intent", return_value=("academic_reply", 0.8)
            ),
            patch.object(pipeline, "extract_information", return_value={}),
            patch.object(
                pipeline,
                "generate_professional_message",
                side_effect=MessageGenerationAPIError(
                    "The LLM API returned HTTP status 503."
                ),
            ),
        ):
            result = pipeline.process_message("Thanks, Ma'am.")

        self.assertIsNone(result["generated_message"])
        self.assertEqual(
            result["generation_error"], "The LLM API returned HTTP status 503."
        )
        self.assertTrue(result["review_required"])

    def test_generation_configuration_error_is_returned(self):
        with (
            patch.object(
                pipeline, "predict_intent", return_value=("academic_reply", 0.8)
            ),
            patch.object(pipeline, "extract_information", return_value={}),
            patch.object(
                pipeline,
                "generate_professional_message",
                side_effect=ValueError("LLM_TIMEOUT_SECONDS must be positive."),
            ),
        ):
            result = pipeline.process_message("Thanks, Ma'am.")

        self.assertIsNone(result["generated_message"])
        self.assertIn("LLM_TIMEOUT_SECONDS", result["generation_error"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
