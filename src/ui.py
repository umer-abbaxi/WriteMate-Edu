from html import escape
from pathlib import Path

import streamlit as st


INTENT_LABELS = {
    "assignment_extension": "Assignment Extension",
    "attendance_request": "Attendance Request",
    "academic_clarification": "Academic Clarification",
    "academic_reply": "Academic Reply",
}
INFORMATION_LABELS = {
    "subject_or_course": "Subject or course",
    "assignment_or_task": "Assignment or task",
    "deadline_or_date": "Deadline or date",
    "requested_extension_date": "Requested extension date",
    "attendance_percentage": "Attendance percentage",
    "reason_for_absence_or_delay": "Reason",
    "requested_action": "Requested action",
}
_PAGES = {}


def configure_navigation(pages: dict) -> None:
    global _PAGES
    _PAGES = pages


def render_styles() -> None:
    css_path = Path(__file__).resolve().parent.parent / "assets" / "write_mate.css"
    st.markdown(
        "<style>{}</style>".format(css_path.read_text(encoding="utf-8")),
        unsafe_allow_html=True,
    )


def render_header() -> None:
    with st.container(key="wm_desktop_nav"):
        brand, home, workspace, how, about, cta = st.columns(
            [2.05, 0.62, 0.9, 1.12, 0.62, 1.05],
            vertical_alignment="center",
        )
        with brand:
            st.page_link(
                _PAGES["home"],
                label="WriteMate Edu",
                icon=":material/auto_awesome:",
                use_container_width=True,
            )
        with home:
            st.page_link(_PAGES["home"], label="Home", use_container_width=True)
        with workspace:
            st.page_link(_PAGES["workspace"], label="Workspace", use_container_width=True)
        with how:
            st.page_link(
                _PAGES["how_it_works"],
                label="How It Works",
                use_container_width=True,
            )
        with about:
            st.page_link(_PAGES["about"], label="About", use_container_width=True)
        with cta:
            with st.container(key="wm_nav_cta"):
                st.page_link(
                    _PAGES["workspace"],
                    label="Start writing",
                    icon=":material/arrow_forward:",
                    use_container_width=True,
                )

    with st.container(key="wm_mobile_nav"):
        brand, menu = st.columns([3, 1], vertical_alignment="center")
        with brand:
            st.page_link(
                _PAGES["home"],
                label="WriteMate Edu",
                icon=":material/auto_awesome:",
                use_container_width=True,
            )
        with menu:
            with st.popover("Menu", icon=":material/menu:", use_container_width=True):
                for key, label in (
                    ("home", "Home"),
                    ("workspace", "Workspace"),
                    ("how_it_works", "How It Works"),
                    ("about", "About"),
                ):
                    st.page_link(_PAGES[key], label=label, use_container_width=True)
                with st.container(key="wm_mobile_cta"):
                    st.page_link(
                        _PAGES["workspace"],
                        label="Start writing",
                        icon=":material/arrow_forward:",
                        use_container_width=True,
                    )


def display_intent(intent: str) -> str:
    return INTENT_LABELS.get(intent, intent.replace("_", " ").title())


def render_analysis(result: dict) -> None:
    intent = escape(display_intent(str(result.get("predicted_intent", ""))))
    confidence = result.get("confidence")
    confidence_label = (
        "{:.0f}%".format(confidence * 100)
        if isinstance(confidence, (int, float))
        else "Unavailable"
    )
    st.markdown(
        '<div class="analysis-row">'
        '<span class="analysis-pill"><i></i><strong>{}</strong></span>'
        '<span class="analysis-pill">Confidence <strong>{}</strong></span>'
        '</div>'.format(intent, escape(confidence_label)),
        unsafe_allow_html=True,
    )

    extracted = result.get("extracted_information") or {}
    visible_items = [
        (INFORMATION_LABELS.get(key, key.replace("_", " ").capitalize()), value)
        for key, value in extracted.items()
        if value is not None and str(value).strip()
    ]
    if visible_items:
        details = "".join(
            '<span class="detail-pill"><b>{}</b> {}</span>'.format(
                escape(str(label)), escape(str(value))
            )
            for label, value in visible_items
        )
        st.markdown(
            '<div class="detail-pills">{}</div>'.format(details),
            unsafe_allow_html=True,
        )


def render_generation_error(result: dict) -> None:
    st.warning(
        "We couldn't generate your professional message right now. "
        "Please try again; your original text is still here."
    )
    generation_error = result.get("generation_error")
    if isinstance(generation_error, str) and generation_error.strip():
        with st.expander("Technical details (debugging)"):
            st.code(generation_error, language=None, wrap_lines=True)


def render_result(result: dict) -> None:
    st.markdown('<div id="results"></div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="result-kicker">WRITEMATE STUDIO</p>'
        '<h2 class="result-heading">Draft ready</h2>',
        unsafe_allow_html=True,
    )
    generated_message = result.get("generated_message")
    if generated_message:
        with st.container(border=True, key="wm_result_panel"):
            st.markdown(
                '<div class="result-label">YOUR DRAFT</div>',
                unsafe_allow_html=True,
            )
            st.code(str(generated_message), language=None, wrap_lines=True)
            st.markdown(
                '<p class="review-note">Review before sending.</p>',
                unsafe_allow_html=True,
            )
    else:
        render_generation_error(result)

    with st.container(border=True):
        render_analysis(result)

    with st.expander("Original & normalized text"):
        st.markdown('<div class="result-label">ORIGINAL</div>', unsafe_allow_html=True)
        st.write(result.get("original_message", ""))
        st.markdown('<div class="result-label">NORMALIZED</div>', unsafe_allow_html=True)
        st.write(result.get("normalized_message", ""))
