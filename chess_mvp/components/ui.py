import streamlit as st

def score_card(label: str, score: int, caption: str = "Demonstration score"):
    st.metric(label, f"{score}/100", help=caption)

def section_title(title: str, subtitle: str | None = None):
    st.subheader(title)
    if subtitle:
        st.caption(subtitle)

def insight_card(title: str, body: str, kind: str = "info"):
    with st.container(border=True):
        st.markdown(f"**{title}**")
        if kind == "success":
            st.success(body)
        elif kind == "warning":
            st.warning(body)
        else:
            st.info(body)
