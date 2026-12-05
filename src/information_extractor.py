import re
from typing import Dict, Optional

try:
    from .normalization import normalize_text
except ImportError:
    from normalization import normalize_text


ExtractionResult = Dict[str, Optional[str]]

_SUBJECT_RE = re.compile(
    r"\b(?:subject|course)\s+"
    r"(?:(?:name\s+)?is\s+|of\s+|:\s*)?"
    r"(?P<value>[^,.?!;]+)",
    re.IGNORECASE,
)
_SUBJECT_SUFFIX_RE = re.compile(
    r"\b(?:for|in)\s+(?:the\s+)?"
    r"(?P<value>[A-Za-z0-9][A-Za-z0-9&'/-]*"
    r"(?:\s+[A-Za-z0-9][A-Za-z0-9&'/-]*){0,3})\s+"
    r"(?:course|subject)\b",
    re.IGNORECASE,
)
_SUBJECT_STOP_WORDS = {
    "aaj",
    "and",
    "are",
    "assignment",
    "at",
    "by",
    "can",
    "could",
    "deadline",
    "due",
    "for",
    "had",
    "hai",
    "has",
    "have",
    "in",
    "is",
    "kal",
    "ke",
    "ki",
    "lecture",
    "mein",
    "on",
    "par",
    "please",
    "project",
    "quiz",
    "report",
    "should",
    "submission",
    "submit",
    "today",
    "tomorrow",
    "was",
    "were",
    "will",
}

_TASK_RE = re.compile(
    r"\b(?:"
    r"lab\s+report|project\s+report|research\s+paper|group\s+project|"
    r"assignment(?:\s+(?:no\.?\s*|number\s*|#\s*)?\d+)?|"
    r"project(?:\s+(?:no\.?\s*|number\s*|#\s*)?\d+)?|"
    r"quiz(?:\s+(?:no\.?\s*|number\s*|#\s*)?\d+)?|"
    r"homework|practical|presentation|report|task|exam|test|lab"
    r")\b",
    re.IGNORECASE,
)

_MONTH = (
    r"jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|"
    r"dec(?:ember)?"
)
_DATE_EXPRESSION = (
    r"(?:"
    r"\d{4}-\d{1,2}-\d{1,2}"
    r"|\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?"
    r"|(?:" + _MONTH + r")\s+\d{1,2}(?:st|nd|rd|th)?(?:,\s*\d{4})?"
    r"|\d{1,2}(?:st|nd|rd|th)?\s+(?:" + _MONTH + r")(?:\s+\d{4})?"
    r"|(?:(?:next|this)\s+)?"
    r"(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|week|month)"
    r"|(?:aglay|agle)\s+haftay?"
    r"|today|tomorrow|tonight|aaj|kal|parson"
    r")"
)
_DATE_RE = re.compile(r"(?<!\w)" + _DATE_EXPRESSION + r"(?!\w)", re.IGNORECASE)
_DEADLINE_CUE_RE = re.compile(
    r"\b(?:deadline|due(?:\s+date)?|last\s+date|aakhri\s+date)\b",
    re.IGNORECASE,
)
_EXTENSION_CUE_RE = re.compile(
    r"\b(?:extension|extend(?:ed)?|extra\s+time|more\s+time|"
    r"one\s+more\s+day|another\s+day|additional\s+day)\b",
    re.IGNORECASE,
)
_REQUEST_TO_SUBMIT_RE = re.compile(
    r"\b(?:could|can|may|would)\s+i\s+"
    r"(?:submit|send|upload|turn\s+in)\b",
    re.IGNORECASE,
)

_REASON_PATTERNS = [
    re.compile(
        r"\b(?:because\s+of|due\s+to|owing\s+to)\s+"
        r"(?P<value>[^,.!?;]+)",
        re.IGNORECASE,
    ),
    re.compile(r"\bbecause\s+(?P<value>[^,.!?;]+)", re.IGNORECASE),
    re.compile(
        r"(?P<value>[^.!?;]+?)\s*,?\s+so\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"(?P<value>[^.!?;]+?)\s*,?\s+is\s+liye\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"(?P<value>[^,.!?;]+?)\s+ki\s+wajah\s+se\b",
        re.IGNORECASE,
    ),
]

_ACTION_PATTERNS = [
    re.compile(
        r"\b(?:could|can|would|may)\s+you\s+(?P<value>[^?.!,;]+)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:could|can|may)\s+i\s+(?P<value>[^?.!,;]+)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bwould\s+it\s+be\s+possible\s+to\s+(?P<value>[^?.!,;]+)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:please|kindly)\s+(?P<value>[^?.!,;]+)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?P<value>extension\b[^?.!,;]*\bmil\s+sakti\s+hai)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:aap|ap)\s+"
        r"(?P<value>(?:check|review|mark|update|consider|approve|"
        r"allow|extend|submit|upload|explain|clarify|guide|bata|samjha)"
        r"\b[^?.!,;]*)",
        re.IGNORECASE,
    ),
]


def _clean_phrase(value: str) -> Optional[str]:
    value = re.sub(r"\s+", " ", value).strip(" \t\r\n,.;:-")
    value = re.sub(
        r"^(?:(?:sir|ma'am|madam|please)\s*[,.:]?\s*)+",
        "",
        value,
        flags=re.IGNORECASE,
    )
    return value or None


def _extract_subject(text: str) -> Optional[str]:
    suffix_match = _SUBJECT_SUFFIX_RE.search(text)
    if suffix_match:
        return _clean_phrase(suffix_match.group("value"))

    match = _SUBJECT_RE.search(text)
    if not match:
        return None

    words = match.group("value").split()
    subject_words = []
    for word in words:
        if word.strip(" '\"").lower() in _SUBJECT_STOP_WORDS:
            break
        subject_words.append(word)
    return _clean_phrase(" ".join(subject_words))


def _extract_task(text: str) -> Optional[str]:
    match = _TASK_RE.search(text)
    return _clean_phrase(match.group(0)) if match else None


def _extract_date(text: str) -> Optional[str]:
    matches = list(_DATE_RE.finditer(text))
    for match in matches:
        context = text[max(0, match.start() - 60) : match.start()]
        if _DEADLINE_CUE_RE.search(context):
            return match.group(0)
    return matches[0].group(0) if matches else None


def _extract_extension_date(text: str) -> Optional[str]:
    for match in _DATE_RE.finditer(text):
        context = text[max(0, match.start() - 80) : match.start()]
        if _EXTENSION_CUE_RE.search(context) or _REQUEST_TO_SUBMIT_RE.search(
            context
        ):
            return match.group(0)
    return None


def _extract_attendance_percentage(text: str) -> Optional[str]:
    match = re.search(
        r"(?<!\w)(\d{1,3}(?:\.\d+)?)\s*(?:%|percent(?:age)?|per\s*cent)(?!\w)",
        text,
        re.IGNORECASE,
    )
    return "{}%".format(match.group(1)) if match else None


def _extract_reason(text: str) -> Optional[str]:
    for pattern in _REASON_PATTERNS:
        match = pattern.search(text)
        if match:
            return _clean_phrase(match.group("value"))
    return None


def _extract_requested_action(text: str) -> Optional[str]:
    for pattern in _ACTION_PATTERNS:
        match = pattern.search(text)
        if match:
            return _clean_phrase(match.group("value"))
    return None


def extract_information(message: str) -> ExtractionResult:
    """Extract explicit academic details from a student message."""
    if not isinstance(message, str):
        raise TypeError("message must be a string.")
    if not message.strip():
        raise ValueError("message must not be empty.")

    normalized_message = normalize_text(message)
    return {
        "subject_or_course": _extract_subject(normalized_message),
        "assignment_or_task": _extract_task(normalized_message),
        "deadline_or_date": _extract_date(normalized_message),
        "requested_extension_date": _extract_extension_date(
            normalized_message
        ),
        "attendance_percentage": _extract_attendance_percentage(
            normalized_message
        ),
        "reason_for_absence_or_delay": _extract_reason(normalized_message),
        "requested_action": _extract_requested_action(normalized_message),
    }


def _main() -> None:
    examples = [
        "For the Data Structures course, assignment 2 is due Friday. "
        "Could I submit it next Monday?",
        "Ma'am, Operating Systems lab report ki deadline aaj hai. "
        "Ghar mein emergency ki wajah se kal submit karunga; "
        "kya extension aglay haftay tak mil sakti hai?",
    ]
    for message in examples:
        print("Original message: {}".format(message))
        for field, value in extract_information(message).items():
            print("  {}: {}".format(field, value))
        print()


if __name__ == "__main__":
    _main()
