import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import requests

from src import message_generator


TEST_EXAMPLES = [
    (
        "assignment_extension",
        "Sir, I could not upload the assignment before the deadline. "
        "May I submit it tomorrow?",
        "Sir, I could not upload the assignment before the deadline. "
        "May I submit it tomorrow?",
        {"assignment_or_task": "assignment", "requested_extension_date": "tomorrow"},
        "Dear Sir, I could not upload the assignment before the deadline. "
        "May I please submit it tomorrow?",
    ),
    (
        "assignment_extension",
        "sir assignment do din late submit kr sakta hun?",
        "Sir, assignment do din late submit kar sakta hun?",
        {"assignment_or_task": "assignment"},
        "Dear Sir, may I submit the assignment two days late?",
    ),
    (
        "attendance_request",
        "Ma'am, my attendance for Tuesday is missing from the portal. "
        "Could you please check it?",
        "Ma'am, my attendance for Tuesday is missing from the portal. "
        "Could you please check it?",
        {"deadline_or_date": "Tuesday"},
        "Dear Ma'am, my attendance for Tuesday is missing from the portal. "
        "Could you please check it?",
    ),
    (
        "attendance_request",
        "sir kal fever ki wajah se class attend nahi kar saka",
        "Sir, kal fever ki wajah se class attend nahi kar saka.",
        {"reason_for_absence_or_delay": "fever"},
        "Dear Sir, I could not attend class because I had a fever.",
    ),
    (
        "academic_clarification",
        "Could you explain how to calculate the mean from this table?",
        "Could you explain how to calculate the mean from this table?",
        {},
        "Dear Sir, could you please explain how to calculate the mean from "
        "this table?",
    ),
    (
        "academic_clarification",
        "maam quiz mein chapter 4 bhi included hai?",
        "Ma'am, quiz mein chapter 4 bhi included hai?",
        {"assignment_or_task": "quiz"},
        "Dear Ma'am, is Chapter 4 also included in the quiz?",
    ),
    (
        "academic_reply",
        "Thank you, Sir. I understand the feedback and will update my report.",
        "Thank you, Sir. I understand the feedback and will update my report.",
        {"assignment_or_task": "report"},
        "Thank you, Sir. I understand your feedback and will update my report.",
    ),
    (
        "academic_reply",
        "jee maam main kal office hours mein aa jaunga",
        "Ji Ma'am, main kal office hours mein aa jaunga.",
        {"deadline_or_date": "kal"},
        "Yes, Ma'am. I will come to office hours tomorrow.",
    ),
]


def _mock_response(content):
    response = unittest.mock.MagicMock()
    response.status_code = 200
    response.content = json.dumps(
        {"choices": [{"message": {"content": content}}]}
    ).encode("utf-8")
    return response


def _http_error(status, body):
    response = unittest.mock.MagicMock()
    response.status_code = status
    response.content = body
    return response


class MessageGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.environment = patch.dict(
            os.environ,
            {
                "LLM_PROVIDER": "groq",
                "LLM_API_KEY": "test-key-not-a-real-secret",
                "LLM_BASE_URL": "https://api.example.test/openai/v1",
                "LLM_MODEL": "test-model",
                "LLM_TIMEOUT_SECONDS": "3",
            },
            clear=True,
        )
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.env_path = Path(self.temporary_directory.name) / ".env"
        self.env_file_path = patch(
            "src.message_generator.ENV_PATH", self.env_path
        )
        self.env_file_path.start()
        self.addCleanup(self.env_file_path.stop)

    def test_eight_intent_examples_with_mocked_api(self):
        for intent, original, normalized, info, expected in TEST_EXAMPLES:
            with self.subTest(intent=intent, original=original):
                with patch(
                    "src.message_generator.requests.post",
                    return_value=_mock_response(expected),
                ) as mocked_post:
                    result = message_generator.generate_professional_message(
                        original, normalized, intent, info
                    )

                self.assertEqual(result, expected)
                mocked_post.assert_called_once()
                request_url = mocked_post.call_args.args[0]
                request_options = mocked_post.call_args.kwargs
                payload = request_options["json"]
                self.assertEqual(
                    request_url,
                    "https://api.example.test/openai/v1/chat/completions",
                )
                self.assertEqual(request_options["timeout"], 3.0)
                self.assertEqual(payload["model"], "test-model")
                self.assertEqual(payload["temperature"], 0.2)
                self.assertEqual(
                    request_options["headers"]["User-Agent"],
                    "WriteMate-Edu/1.0",
                )
                self.assertEqual(
                    request_options["headers"]["Content-Type"],
                    "application/json",
                )
                user_data = json.loads(payload["messages"][1]["content"])
                self.assertEqual(user_data["original_message"], original)
                self.assertEqual(user_data["normalized_message"], normalized)
                self.assertEqual(user_data["intent"], intent)
                self.assertEqual(user_data["extracted_information"], info)
                self.assertIn("Do not invent", payload["messages"][0]["content"])
                self.assertIn(
                    "supporting context", payload["messages"][0]["content"]
                )
                self.assertEqual(
                    request_options["headers"]["Authorization"],
                    "Bearer test-key-not-a-real-secret",
                )

    def test_output_is_only_trimmed_generated_message(self):
        expected = "Dear Sir, may I submit the assignment tomorrow?"
        with patch(
            "src.message_generator.requests.post",
            return_value=_mock_response("  " + expected + "\n"),
        ):
            result = message_generator.generate_professional_message(
                "May I submit tomorrow?",
                "May I submit tomorrow?",
                "assignment_extension",
                {},
            )
        self.assertEqual(result, expected)
        self.assertNotIn("tomorrow's date", result)

    def test_empty_input_is_rejected_without_api_call(self):
        with patch("src.message_generator.requests.post") as mocked_post:
            with self.assertRaises(ValueError):
                message_generator.generate_professional_message(
                    " ", "normalized", "academic_reply", {}
                )
        mocked_post.assert_not_called()

    def test_missing_api_key_is_reported_without_exposing_a_key(self):
        with patch.dict(os.environ, {"LLM_API_KEY": ""}, clear=True):
            with patch("src.message_generator.requests.post") as mocked_post:
                with self.assertRaises(
                    message_generator.MissingAPIKeyError
                ) as raised:
                    message_generator.generate_professional_message(
                        "Thanks", "Thanks", "academic_reply", {}
                    )
        mocked_post.assert_not_called()
        self.assertNotIn("test-key", str(raised.exception))

    def test_api_key_and_configuration_are_read_from_dotenv(self):
        self.env_path.write_text(
            "LLM_PROVIDER=groq\n"
            "LLM_API_KEY=dotenv-test-key\n"
            "LLM_BASE_URL=https://dotenv.example.test/v1\n"
            "LLM_MODEL=dotenv-model\n"
            "LLM_TIMEOUT_SECONDS=5\n",
            encoding="utf-8",
        )
        expected = "Thank you, Ma'am."
        with patch.dict(os.environ, {}, clear=True):
            with patch(
                "src.message_generator.requests.post",
                return_value=_mock_response(expected),
            ) as mocked_post:
                result = message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )

        request_url = mocked_post.call_args.args[0]
        request_options = mocked_post.call_args.kwargs
        payload = request_options["json"]
        self.assertEqual(result, expected)
        self.assertEqual(
            request_url,
            "https://dotenv.example.test/v1/chat/completions",
        )
        self.assertEqual(
            request_options["headers"]["Authorization"],
            "Bearer dotenv-test-key",
        )
        self.assertEqual(payload["model"], "dotenv-model")
        self.assertEqual(request_options["timeout"], 5.0)

    def test_http_403_includes_sanitized_json_provider_message(self):
        error = _http_error(
            403,
            (
                '{"error":{"message":"Access denied for model test-model. '
                'Authorization: Bearer test-key-not-a-real-secret; '
                '\\"x-api-key\\": \\"other-secret\\""}}'
            ).encode("utf-8"),
        )
        with patch("src.message_generator.requests.post", return_value=error):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ) as raised:
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )
        self.assertIn("403", str(raised.exception))
        self.assertIn("Access denied for model [REDACTED]", str(raised.exception))
        self.assertNotIn("test-key", str(raised.exception))
        self.assertNotIn("other-secret", str(raised.exception))
        self.assertNotIn("Bearer", str(raised.exception))

    def test_http_401_includes_json_provider_message(self):
        error = _http_error(
            401,
            b'{"error":{"message":"Invalid API key","type":"authentication_error"}}',
        )
        with patch("src.message_generator.requests.post", return_value=error):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ) as raised:
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )
        self.assertIn("401", str(raised.exception))
        self.assertIn("Invalid API key", str(raised.exception))

    def test_non_json_http_error_includes_plain_text_message(self):
        error = _http_error(502, b"Gateway temporarily unavailable")
        with patch("src.message_generator.requests.post", return_value=error):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ) as raised:
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )
        self.assertIn("502", str(raised.exception))
        self.assertIn("Gateway temporarily unavailable", str(raised.exception))

    def test_malformed_http_error_body_uses_safe_fallback(self):
        error = _http_error(503, b'{"error":{"message":')
        with patch("src.message_generator.requests.post", return_value=error):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ) as raised:
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )
        self.assertEqual(
            str(raised.exception),
            "The LLM API returned HTTP status 503.",
        )

    def test_http_error_does_not_expose_a_python_traceback(self):
        error = _http_error(
            500,
            json.dumps(
                {
                    "error": {
                        "message": 'Traceback (most recent call last):\n'
                        '  File "internal.py", line 12, in request'
                    }
                }
            ).encode("utf-8"),
        )
        with patch("src.message_generator.requests.post", return_value=error):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ) as raised:
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )
        self.assertEqual(
            str(raised.exception),
            "The LLM API returned HTTP status 500.",
        )

    def test_http_error_message_is_truncated(self):
        long_message = "Provider detail " * 100
        error = _http_error(
            400,
            json.dumps({"error": {"message": long_message}}).encode("utf-8"),
        )
        with patch("src.message_generator.requests.post", return_value=error):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ) as raised:
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )
        self.assertTrue(str(raised.exception).endswith("..."))
        self.assertLessEqual(
            len(str(raised.exception).split(". ", 1)[1]),
            message_generator.MAX_HTTP_ERROR_MESSAGE_LENGTH,
        )

    def test_connection_failure_is_reported(self):
        with patch(
            "src.message_generator.requests.post",
            side_effect=requests.ConnectionError("connection failed"),
        ):
            with self.assertRaises(
                message_generator.MessageGenerationConnectionError
            ):
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )

    def test_timeout_is_reported(self):
        with patch(
            "src.message_generator.requests.post",
            side_effect=requests.Timeout(),
        ):
            with self.assertRaises(
                message_generator.MessageGenerationConnectionError
            ):
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )

    def test_invalid_intent_and_context_are_rejected(self):
        with self.assertRaises(ValueError):
            message_generator.generate_professional_message(
                "Hello", "Hello", "unknown_intent", {}
            )
        with self.assertRaises(TypeError):
            message_generator.generate_professional_message(
                "Hello",
                "Hello",
                "academic_reply",
                {"attendance_percentage": 80},
            )

    def test_malformed_api_response_is_reported(self):
        response = unittest.mock.MagicMock()
        response.status_code = 200
        response.content = b'{"choices":[]}'
        with patch(
            "src.message_generator.requests.post", return_value=response
        ):
            with self.assertRaises(
                message_generator.MessageGenerationAPIError
            ):
                message_generator.generate_professional_message(
                    "Thanks", "Thanks", "academic_reply", {}
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
