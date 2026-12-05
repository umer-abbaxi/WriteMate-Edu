import streamlit as st

from src.ui import (
    render_generation_error as _render_generation_error,
    render_header,
    render_result as _render_result,
    render_styles,
    configure_navigation,
)


st.set_page_config(
    page_title="WriteMate Edu | Your Words, Elevated",
    page_icon="W",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def render_home() -> None:
    copy_col, visual_col = st.columns([0.88, 1.12], vertical_alignment="center")
    with copy_col:
        st.markdown(
            """
            <section class="hero-copy">
              <p class="eyebrow"><span class="eyebrow-line"></span> WRITEMATE EDU</p>
              <h1>Your Words.<br><span>Elevated.</span></h1>
              <p class="hero-description">Informal to professional. Instantly.</p>
            </section>
            """,
            unsafe_allow_html=True,
        )
        with st.container(key="wm_hero_primary"):
            st.page_link(
                "pages/workspace.py",
                label="Start writing",
                icon=":material/arrow_forward:",
                use_container_width=True,
            )
    with visual_col:
        st.html(
            """
            <div class="wm-scene" id="wm-scene" aria-label="Floating message layers around an emerald AI core">
              <div class="scene-halo"></div>
              <div class="scene-ring ring-a"></div>
              <div class="scene-ring ring-b"></div>
              <div class="scene-core"><span>W</span><i></i></div>
              <div class="scene-card draft-card">
                <div class="scene-card-label"><b></b> YOUR MESSAGE</div>
                <div class="scene-lines"><i></i><i></i><i></i></div>
                <span class="scene-card-foot">Roman Urdu · English · Mixed</span>
              </div>
              <div class="scene-card refined-card">
                <div class="scene-card-label"><b class="shine"></b> REFINED DRAFT</div>
                <div class="scene-lines bright"><i></i><i></i><i></i></div>
                <span class="scene-card-foot">Clear · Polite · Yours</span>
              </div>
              <div class="scene-chip chip-top"><span></span> Meaning first</div>
              <div class="scene-chip chip-bottom">✳ &nbsp; Academic tone</div>
              <div class="scene-caption">A little more you, at your best.</div>
            </div>
            <style>
              .wm-scene * { box-sizing: border-box; }
              .wm-scene { --rx: 0deg; --ry: 0deg; --mx: 0px; --my: 0px; position: relative; height: 455px; width: 100%; perspective: 1000px; isolation: isolate; overflow: hidden; transform-style: preserve-3d; color: #c1cac4; font-family: "Plus Jakarta Sans", "Segoe UI", sans-serif; }
              .wm-scene .scene-halo { position: absolute; width: 340px; height: 340px; left: 50%; top: 43%; translate: -50% -50%; border-radius: 50%; background: radial-gradient(circle, rgba(52,211,153,.22), rgba(22,163,106,.08) 42%, transparent 72%); filter: blur(7px); animation: wm-halo 5s ease-in-out infinite; }
              .wm-scene .scene-ring { position: absolute; left: 50%; top: 43%; width: 355px; height: 150px; border: 1px solid rgba(52,211,153,.2); border-radius: 50%; transform: translate(-50%,-50%) rotate(-24deg); }
              .wm-scene .ring-b { width: 300px; height: 240px; border-color: rgba(193,202,196,.13); transform: translate(-50%,-50%) rotate(42deg); }
              .wm-scene .scene-core { position: absolute; z-index: 1; left: 50%; top: 43%; display: grid; place-items: center; width: 112px; height: 112px; border: 1px solid rgba(52,211,153,.68); border-radius: 34px; background: radial-gradient(circle at 35% 25%, #44e6a4, #16895d 60%, #104b36); box-shadow: 0 0 38px rgba(52,211,153,.38), inset 0 1px 14px rgba(255,255,255,.25); color: #fff; font: 700 42px/1 "Space Grotesk", sans-serif; transform: translate(calc(-50% + var(--mx)), calc(-50% + var(--my))) rotateX(var(--rx)) rotateY(var(--ry)) rotateZ(-8deg); transition: transform .18s ease-out; animation: wm-core-float 5s ease-in-out infinite; }
              .wm-scene .scene-core i { position: absolute; inset: -10px; border: 1px solid rgba(52,211,153,.28); border-radius: 38px; transform: translateZ(-12px); }
              .wm-scene .scene-card { position: absolute; z-index: 2; width: 230px; padding: 17px 18px 15px; border: 1px solid rgba(139,160,146,.3); border-radius: 16px; background: linear-gradient(145deg, rgba(54,63,57,.92), rgba(38,45,41,.93)); box-shadow: 0 24px 55px rgba(0,0,0,.32); backdrop-filter: blur(14px); transition: transform .22s ease-out; }
              .wm-scene .draft-card { left: 4%; top: 11%; transform: translate3d(var(--mx), var(--my), 15px) rotateY(13deg) rotateZ(-7deg); animation: wm-card-a 7s ease-in-out infinite; }
              .wm-scene .refined-card { right: 3%; bottom: 17%; transform: translate3d(calc(var(--mx) * -.55), calc(var(--my) * -.55), 42px) rotateY(-12deg) rotateZ(5deg); animation: wm-card-b 6s ease-in-out infinite; }
              .wm-scene .scene-card-label { display: flex; align-items: center; gap: 8px; color: #a7b3aa; font: 600 9px/1.2 "JetBrains Mono", monospace; letter-spacing: .12em; }
              .wm-scene .scene-card-label b { width: 7px; height: 7px; border-radius: 50%; background: #929d95; box-shadow: 0 0 0 4px rgba(193,202,196,.08); }
              .wm-scene .scene-card-label b.shine { background: #34d399; box-shadow: 0 0 12px rgba(52,211,153,.8); }
              .wm-scene .scene-lines { display: grid; gap: 8px; margin: 19px 0 16px; }
              .wm-scene .scene-lines i { display: block; width: 94%; height: 6px; border-radius: 5px; background: #526057; }
              .wm-scene .scene-lines i:nth-child(2) { width: 76%; }
              .wm-scene .scene-lines i:nth-child(3) { width: 55%; }
              .wm-scene .scene-lines.bright i { background: linear-gradient(90deg, rgba(52,211,153,.78), rgba(52,211,153,.18)); }
              .wm-scene .scene-card-foot { color: #9aa79e; font-size: 10px; }
              .wm-scene .scene-chip { position: absolute; z-index: 3; display: flex; align-items: center; padding: 9px 13px; border: 1px solid rgba(139,160,146,.25); border-radius: 999px; background: rgba(48,57,51,.88); box-shadow: 0 10px 24px rgba(0,0,0,.2); color: #d3ddd6; font-size: 10px; font-weight: 600; animation: wm-chip-float 5s ease-in-out infinite; }
              .wm-scene .scene-chip span { width: 6px; height: 6px; margin-right: 8px; border-radius: 50%; background: #34d399; box-shadow: 0 0 9px #34d399; }
              .wm-scene .chip-top { top: 8%; right: 6%; }
              .wm-scene .chip-bottom { bottom: 13%; left: 4%; animation-delay: -2s; }
              .wm-scene .scene-caption { position: absolute; bottom: 1%; left: 50%; color: #929d95; font-size: 11px; letter-spacing: .03em; transform: translateX(-50%); white-space: nowrap; }
              @keyframes wm-halo { 0%,100% { opacity: .7; scale: .94; } 50% { opacity: 1; scale: 1.08; } }
              @keyframes wm-core-float { 0%,100% { translate: 0 0; } 50% { translate: 0 -7px; } }
              @keyframes wm-card-a { 0%,100% { margin-top: 0; } 50% { margin-top: -7px; } }
              @keyframes wm-card-b { 0%,100% { margin-bottom: 0; } 50% { margin-bottom: -8px; } }
              @keyframes wm-chip-float { 0%,100% { translate: 0 0; } 50% { translate: 0 -5px; } }
              @media (max-width: 700px) { .wm-scene { height: 390px; } .wm-scene .scene-card { width: 195px; padding: 14px; } .wm-scene .draft-card { left: 0; top: 8%; } .wm-scene .refined-card { right: 0; bottom: 17%; } .wm-scene .scene-core { width: 88px; height: 88px; border-radius: 27px; font-size: 34px; } .wm-scene .scene-ring { width: 290px; } .wm-scene .ring-b { width: 250px; } .wm-scene .scene-halo { width: 280px; height: 280px; } }
              @media (prefers-reduced-motion: reduce) { .wm-scene *, .wm-scene *::before, .wm-scene *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; } }
            </style>
            <script>
              const scene = document.getElementById("wm-scene");
              if (scene && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
                scene.addEventListener("pointermove", (event) => {
                  const bounds = scene.getBoundingClientRect();
                  const x = (event.clientX - bounds.left) / bounds.width - 0.5;
                  const y = (event.clientY - bounds.top) / bounds.height - 0.5;
                  scene.style.setProperty("--ry", `${x * 8}deg`);
                  scene.style.setProperty("--rx", `${-y * 8}deg`);
                  scene.style.setProperty("--mx", `${x * 10}px`);
                  scene.style.setProperty("--my", `${y * 10}px`);
                });
                scene.addEventListener("pointerleave", () => {
                  scene.style.setProperty("--rx", "0deg");
                  scene.style.setProperty("--ry", "0deg");
                  scene.style.setProperty("--mx", "0px");
                  scene.style.setProperty("--my", "0px");
                });
              }
            </script>
            """,
            unsafe_allow_javascript=True,
        )

    st.markdown(
        """
        <div class="home-rail" aria-label="WriteMate capabilities">
          <span>ROMAN URDU</span><i></i><span>MIXED LANGUAGE</span><i></i>
          <span>ACADEMIC ENGLISH</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    home_page = st.Page(render_home, title="Home", url_path="home", default=True)
    workspace_page = st.Page(
        "pages/workspace.py", title="Workspace", url_path="workspace"
    )
    how_it_works_page = st.Page(
        "pages/how_it_works.py", title="How It Works", url_path="how-it-works"
    )
    about_page = st.Page("pages/about.py", title="About", url_path="about")
    configure_navigation(
        {
            "home": home_page,
            "workspace": workspace_page,
            "how_it_works": how_it_works_page,
            "about": about_page,
        }
    )
    pages = [
        home_page,
        workspace_page,
        how_it_works_page,
        about_page,
    ]
    current_page = st.navigation(pages, position="hidden")
    render_styles()
    render_header()
    current_page.run()


if __name__ == "__main__":
    main()
