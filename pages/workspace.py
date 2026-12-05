import logging

import streamlit as st

from src.pipeline import process_message
from src.ui import render_result


EXAMPLES = [
    (
        "Ask for an extension",
        "Sir, I could not complete the assignment today. Could I submit it tomorrow?",
    ),
    (
        "Attendance correction",
        "Ma'am, I attended Tuesday's lecture, but my attendance is missing from the portal. Could you please check it?",
    ),
    (
        "Clarify a course topic",
        "Sir, could you explain how the chain rule applies to this question?",
    ),
]


def _clear_result() -> None:
    st.session_state["pipeline_result"] = None
    st.session_state["input_error"] = None


def _set_example(message: str) -> None:
    st.session_state["message_input"] = message
    _clear_result()


def _clear_input() -> None:
    st.session_state["message_input"] = ""
    _clear_result()


def main() -> None:
    st.markdown(
        """
        <section class="page-heading">
          <p class="eyebrow">WRITING STUDIO</p>
          <h1>Your next message.<br><span>Handled.</span></h1>
        </section>
        """,
        unsafe_allow_html=True,
    )

    for key, value in (
        ("message_input", ""),
        ("pipeline_result", None),
        ("input_error", None),
        ("processing", False),
        ("pending_message", None),
    ):
        if key not in st.session_state:
            st.session_state[key] = value

    with st.container(border=True, key="workspace-card"):
        st.markdown('<p class="workspace-title">Your message</p>', unsafe_allow_html=True)
        st.markdown('<div class="section-kicker">START WITH A DRAFT</div>', unsafe_allow_html=True)
        example_columns = st.columns(len(EXAMPLES))
        for column, (label, example) in zip(example_columns, EXAMPLES):
            with column:
                st.button(
                    label,
                    key="example_{}".format(label.lower().replace(" ", "_")),
                    on_click=_set_example,
                    args=(example,),
                    disabled=st.session_state["processing"],
                    use_container_width=True,
                )

        message = st.text_area(
            "Your message",
            key="message_input",
            placeholder="Type in Roman Urdu, English, or a mix...",
            height=190,
            max_chars=2000,
            label_visibility="collapsed",
            disabled=st.session_state["processing"],
        )
        submit_col, clear_col, count_col = st.columns([1.5, 0.8, 1.6])
        with submit_col:
            submitted = st.button(
                "Generate message",
                type="primary",
                key="improve_message",
                disabled=st.session_state["processing"],
                use_container_width=True,
            )
        with clear_col:
            st.button(
                "Clear draft",
                key="clear_message",
                on_click=_clear_input,
                disabled=st.session_state["processing"],
                use_container_width=True,
            )
        with count_col:
            st.markdown(
                '<div class="character-count">{:,} / 2,000</div>'.format(len(message)),
                unsafe_allow_html=True,
            )

    if submitted:
        if not isinstance(message, str) or not message.strip():
            st.session_state["input_error"] = (
                "Enter a message first, and we’ll help you refine it."
            )
            st.session_state["pipeline_result"] = None
        else:
            st.session_state["pending_message"] = message
            st.session_state["processing"] = True
            st.session_state["input_error"] = None
            st.session_state["pipeline_result"] = None
            st.rerun()

    if st.session_state["processing"]:
        pending_message = st.session_state["pending_message"]
        with st.spinner("Finding the right words..."):
            try:
                st.session_state["pipeline_result"] = process_message(pending_message)
            except (ValueError, TypeError, OSError, ImportError, EOFError) as error:
                logging.getLogger(__name__).error(
                    "Message processing failed (%s).", type(error).__name__
                )
                st.session_state["pipeline_result"] = None
                st.session_state["input_error"] = (
                    "We couldn't process this message right now. "
                    "Please try again in a moment."
                )
        st.session_state["processing"] = False
        st.session_state["pending_message"] = None
        st.rerun()

    if st.session_state["input_error"]:
        st.error(st.session_state["input_error"])

    result = st.session_state["pipeline_result"]
    if result:
        render_result(result)
        st.button(
            "Clear and start again",
            key="clear_results",
            on_click=_clear_input,
        )

    st.markdown(
        """
        <p class="privacy-note">
          Only sent to the AI provider when you generate.
        </p>
        """,
        unsafe_allow_html=True,
    )


main()
