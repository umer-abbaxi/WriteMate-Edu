from src.information_extractor import extract_information
from src.normalization import normalize_text


TEST_MESSAGES = [
    (
        "assignment_extension",
        "For the Data Structures course, assignment 2 is due Friday. "
        "Could I submit it next Monday?",
    ),
    (
        "assignment_extension",
        "Ma'am, for the Operating Systems course, lab report ki deadline aaj hai. "
        "Ghar mein emergency ki wajah se kal submit karunga; "
        "kya extension aglay haftay tak mil sakti hai?",
    ),
    (
        "assignment_extension",
        "I could not finish the database assignment because the portal was down.",
    ),
    (
        "attendance_request",
        "My attendance is 68 percent because of a fever. "
        "Could you correct the record?",
    ),
    (
        "attendance_request",
        "Sir, meri attendance 72% hai. Transport issue ki wajah se lecture "
        "miss nahi kar saka; please meri attendance check kar dein.",
    ),
    (
        "attendance_request",
        "I missed Tuesday's lecture due to a bus breakdown. "
        "Please consider my attendance.",
    ),
    (
        "academic_clarification",
        "The course is Biology. Could you explain how osmosis differs "
        "from diffusion?",
    ),
    (
        "academic_clarification",
        "Ma'am, quiz mein chapter 3 bhi included hai ya nahi?",
    ),
    (
        "academic_clarification",
        "Could you clarify whether the lab report needs a PDF or Word file?",
    ),
    (
        "academic_reply",
        "Thanks, Ma'am. I understand the revised lab instructions and "
        "will follow them.",
    ),
    (
        "academic_reply",
        "Understood, Sir. I will attend office hours tomorrow.",
    ),
    (
        "academic_reply",
        "Jee Ma'am, I'll submit the project report by Friday.",
    ),
]

EXPECTED_FIELDS = [
    (0, "subject_or_course", "Data Structures"),
    (0, "assignment_or_task", "assignment 2"),
    (0, "deadline_or_date", "Friday"),
    (0, "requested_extension_date", "next Monday"),
    (1, "subject_or_course", "Operating Systems"),
    (1, "assignment_or_task", "lab report"),
    (1, "deadline_or_date", "aaj"),
    (1, "requested_extension_date", "aglay haftay"),
    (1, "reason_for_absence_or_delay", "Ghar mein emergency"),
    (1, "requested_action", "extension aglay haftay tak mil sakti hai"),
    (2, "reason_for_absence_or_delay", "the portal was down"),
    (3, "attendance_percentage", "68%"),
    (3, "reason_for_absence_or_delay", "a fever"),
    (3, "requested_action", "correct the record"),
    (4, "attendance_percentage", "72%"),
    (4, "reason_for_absence_or_delay", "Transport issue"),
    (4, "requested_action", "meri attendance check kar dein"),
    (5, "deadline_or_date", "Tuesday"),
    (5, "reason_for_absence_or_delay", "a bus breakdown"),
    (5, "requested_action", "consider my attendance"),
    (6, "subject_or_course", "Biology"),
    (6, "requested_action", "explain how osmosis differs from diffusion"),
    (7, "assignment_or_task", "quiz"),
    (8, "assignment_or_task", "lab report"),
    (8, "requested_action", "clarify whether the lab report needs a PDF or Word file"),
    (10, "deadline_or_date", "tomorrow"),
    (11, "assignment_or_task", "project report"),
    (11, "deadline_or_date", "Friday"),
]


def main() -> None:
    print("WRITEMATE EDU - INFORMATION EXTRACTION TEST")
    print("-" * 72)
    assert len(TEST_MESSAGES) >= 10
    assert {
        category for category, _ in TEST_MESSAGES
    } == {
        "assignment_extension",
        "attendance_request",
        "academic_clarification",
        "academic_reply",
    }

    results = []
    for index, (category, message) in enumerate(TEST_MESSAGES):
        result = extract_information(message)
        results.append(result)
        print("\nExample {} ({})".format(index + 1, category))
        print("Original message:   {}".format(message))
        print("Normalized message: {}".format(normalize_text(message)))
        for field, value in result.items():
            print("{}: {}".format(field, value))

    for index, field, expected in EXPECTED_FIELDS:
        actual = results[index][field]
        assert actual == expected, (
            "Example {} field '{}' expected {!r}, got {!r}".format(
                index + 1, field, expected, actual
            )
        )

    assert results[2]["deadline_or_date"] is None
    assert results[2]["requested_extension_date"] is None
    assert results[9]["requested_action"] is None

    try:
        extract_information("   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Empty input should raise ValueError.")

    print("\nAll {} extraction examples passed.".format(len(TEST_MESSAGES)))


if __name__ == "__main__":
    main()
