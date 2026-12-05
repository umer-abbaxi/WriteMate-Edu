import streamlit as st

def main() -> None:
    st.markdown(
        """
        <section class="page-heading">
          <p class="eyebrow">THE PIPELINE</p>
          <h1>Five steps.<br><span>One clear voice.</span></h1>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <p class="pipeline-intro">The real WriteMate processing flow.</p>
        <section class="pipeline-visual" aria-label="Normalize, classify, extract, generate, and review">
          <article class="pipeline-step"><span class="pipeline-node">01</span><h3>Normalize</h3><p>Roman Urdu and mixed text</p></article>
          <article class="pipeline-step"><span class="pipeline-node">02</span><h3>Classify</h3><p>Academic intent</p></article>
          <article class="pipeline-step"><span class="pipeline-node">03</span><h3>Extract</h3><p>Relevant details</p></article>
          <article class="pipeline-step"><span class="pipeline-node">04</span><h3>Generate</h3><p>Professional English</p></article>
          <article class="pipeline-step"><span class="pipeline-node">05</span><h3>Review</h3><p>Your meaning, your call</p></article>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height:1.5rem"></div>', unsafe_allow_html=True)
    st.page_link(
        "pages/workspace.py",
        label="Open writing studio",
        icon=":material/arrow_forward:",
        use_container_width=True,
    )


main()
