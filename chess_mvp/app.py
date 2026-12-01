import streamlit as st
from pathlib import Path
from analysis.pgn_parser import parse_pgn_text
from analysis.demo_report import PROFILE, STRENGTHS, FOCUS, TIPS, STUDY
from components.ui import score_card, section_title, insight_card

st.set_page_config(page_title="Chess Learning Prototype", page_icon="♟️", layout="wide")
css = Path(__file__).parent / "assets" / "style.css"
if css.exists():
    st.markdown(css.read_text(encoding="utf-8"), unsafe_allow_html=True)

st.sidebar.title("Chess Learning")
page = st.sidebar.radio("Navigate", ["Home", "My Progress", "Study", "Settings"])
st.sidebar.caption("Prototype • sample analysis clearly labeled")

if "game_meta" not in st.session_state:
    st.session_state.game_meta = None
if "report_open" not in st.session_state:
    st.session_state.report_open = False

def load_sample():
    sample = """[Event "Prototype Sample"]
[Site "Local demo"]
[Date "2026.12.01"]
[White "Player A"]
[Black "Player B"]
[Result "1-0"]

1. e4 e5 2. Nf3 Nc6 3. Bc4 Bc5 4. c3 Nf6 5. d4 exd4 6. cxd4 Bb4+ 7. Nc3 Nxe4 8. O-O Bxc3 9. bxc3 O-O 10. Re1 d5 1-0
"""
    st.session_state.game_meta = parse_pgn_text(sample)
    st.session_state.report_open = True

def render_report(meta):
    st.markdown("### Game review")
    st.caption("Illustrative analysis • Scores, observations, and tips are sample data, not calculated from this game.")
    st.markdown(f"**{meta['white']}** vs **{meta['black']}** · {meta['result']} · {meta['full_moves']} moves")
    c1,c2,c3 = st.columns(3)
    c1.metric("Result", meta["result"])
    c2.metric("Move count", meta["full_moves"])
    c3.metric("Date", meta["date"])
    st.divider()
    st.subheader("Your game profile · Demo scores")
    st.bar_chart(PROFILE, horizontal=True)
    strongest = max(PROFILE, key=PROFILE.get)
    lowest = min(PROFILE, key=PROFILE.get)
    a,b=st.columns(2)
    with a: score_card(f"Relative demo strength · {strongest}", PROFILE[strongest])
    with b: score_card(f"Demo focus · {lowest}", PROFILE[lowest])
    st.subheader("What went well")
    for s in STRENGTHS: st.success(s)
    st.subheader("Areas to work on")
    for s in FOCUS: st.warning(s)
    st.subheader("Tips for your next game")
    for i,t in enumerate(TIPS,1): st.markdown(f"**{i}.** {t}")
    st.subheader("Suggested study")
    for title,desc,duration in STUDY:
        with st.container(border=True):
            st.markdown(f"**{title}** · {duration}")
            st.write(desc)
    with st.expander("Game information"):
        st.write({"Event":meta["event"],"Site":meta["site"],"Opening":meta["opening"],"PGN plies parsed":meta["plies"]})

if page == "Home":
    st.title("Understand your chess. Improve your way.")
    st.write("Your games can tell you more than just whether you won or lost.")
    with st.container(border=True):
        st.markdown("### Analyze a game")
        st.write("Upload a PGN file to view game metadata and a demonstration learning report.")
        uploaded = st.file_uploader("Choose PGN file", type=["pgn"])
        if uploaded is not None:
            try:
                text = uploaded.getvalue().decode("utf-8", errors="replace")
                st.session_state.game_meta = parse_pgn_text(text)
                st.session_state.report_open = True
                st.success("Game parsed successfully.")
            except ValueError as err:
                st.error(str(err))
        if st.button("Try sample game", type="primary"):
            load_sample()
    if st.session_state.report_open and st.session_state.game_meta:
        render_report(st.session_state.game_meta)
    else:
        st.info("Upload a game or load the sample to begin. Your analysis will appear here.")
elif page == "My Progress":
    st.title("My Progress")
    st.caption("Cross-game patterns require multiple real analyses. This page uses sample placeholders.")
    st.metric("Games analyzed in this session", 1 if st.session_state.game_meta else 0)
    insight_card("Example recurring weakness", "Missing opponent threats before committing to an attacking move. This is demo text, not a detected pattern.", "warning")
    insight_card("Example developing strength", "Converting initiative into active play. Demo placeholder.", "success")
    st.write("Trend charts will be added after real metrics and saved history are designed.")
elif page == "Study":
    st.title("Study Library")
    st.write("A small manually curated library. These cards are general learning suggestions, not personalized from engine analysis.")
    for title,desc,duration in STUDY:
        with st.container(border=True):
            st.markdown(f"### {title}")
            st.write(desc)
            st.caption(f"Suggested time: {duration}")
    st.subheader("Quick study topics")
    st.write("Tactics · Defense · Opening principles · Endgames · Candidate moves")
elif page == "Settings":
    st.title("Settings & game context")
    st.write("Optional context can help explain goals and feelings about a game; it does not change parsed game facts.")
    with st.form("context_form"):
        practice = st.text_input("What were you trying to practice?")
        mode = st.selectbox("Playing context", ["Casual", "Competitive", "Training", "Other"])
        rushed = st.selectbox("Did you feel rushed?", ["Not sure", "No", "Somewhat", "Yes"])
        notes = st.text_area("Anything else you want to add?")
        submitted = st.form_submit_button("Save context")
    if submitted:
        st.session_state.game_context = {"practice":practice,"mode":mode,"rushed":rushed,"notes":notes}
        st.success("Context saved for this session.")
    if st.session_state.get("game_context"):
        st.json(st.session_state.game_context)

st.sidebar.divider()
st.sidebar.caption("No accounts • No external AI • No persistent uploads")
