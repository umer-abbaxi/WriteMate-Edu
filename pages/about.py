import streamlit as st

def main() -> None:
    st.markdown(
        """
        <section class="page-heading">
          <p class="eyebrow">ABOUT WRITEMATE</p>
          <h1>Made for the words<br><span>between languages.</span></h1>
          <p>Professional academic English, shaped from how you naturally write.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="about-visual">
          <div>
            <div class="about-flow">
              <span class="about-token">Roman Urdu</span><span class="about-arrow">↗</span>
              <span class="about-token">Mixed language</span><span class="about-arrow">→</span>
              <span class="about-token">Academic English</span>
            </div>
            <p class="about-caption">Built for university communication. Meaning stays yours.</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height:1.4rem"></div>', unsafe_allow_html=True)
    st.page_link(
        "pages/workspace.py",
        label="Start writing",
        icon=":material/arrow_forward:",
        use_container_width=True,
    )


main()
