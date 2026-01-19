import streamlit as st

st.set_page_config(layout="wide")
st.title("🏆 Live Quiz Scoreboard")

teams = [
    "Gamma & Delta",
    "Equity Lens",
    "Finaholics",
    "Debt Busters",
    "Michael",
    "FinMasters"
]

rounds = [
    "Figuring Out",
    "Mind The Clues",
    "Call It First",
    "Rapid Fire"
]

if "scores" not in st.session_state:
    st.session_state.scores = {
        team: {rnd: 0 for rnd in rounds} for team in teams
    }

col1, col2 = st.columns(2)
team = col1.selectbox("Select Team", teams)
rnd = col2.selectbox("Select Round", rounds)

b1, b2, b3, b4 = st.columns(4)

def update(points):
    st.session_state.scores[team][rnd] += points

if b1.button("+10"):
    update(10)
if b2.button("-10"):
    update(-10)
if b3.button("+20"):
    update(20)
if b4.button("-5"):
    update(-5)

st.divider()

st.subheader("📊 Scoreboard")

header = st.columns(6)
header[0].markdown("**Team**")
header[1].markdown("**Figuring**")
header[2].markdown("**Clues**")
header[3].markdown("**Call First**")
header[4].markdown("**Rapid**")
header[5].markdown("**TOTAL**")

for team in teams:
    total = sum(st.session_state.scores[team].values())
    row = st.columns(6)
    row[0].write(team)
    row[1].write(st.session_state.scores[team]["Figuring Out"])
    row[2].write(st.session_state.scores[team]["Mind The Clues"])
    row[3].write(st.session_state.scores[team]["Call It First"])
    row[4].write(st.session_state.scores[team]["Rapid Fire"])
    row[5].write(total)

if st.button("🔄 Reset All Scores"):
    for team in teams:
        for rnd in rounds:
            st.session_state.scores[team][rnd] = 0
