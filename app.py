import streamlit as st
import pickle
import pandas as pd

pipe = pickle.load(open('pipe.pkl', 'rb'))

teams = [
    'Chennai Super Kings',
    'Delhi Capitals',
    'Kings XI Punjab',
    'Kolkata Knight Riders',
    'Mumbai Indians',
    'Rajasthan Royals',
    'Royal Challengers Bangalore',
    'Sunrisers Hyderabad'
]

cities = [
    'Abu Dhabi',
    'Ahmedabad',
    'Bangalore',
    'Bengaluru',
    'Bloemfontein',
    'Cape Town',
    'Centurion',
    'Chandigarh',
    'Chennai',
    'Cuttack',
    'Delhi',
    'Dharamsala',
    'Dubai',
    'Durban',
    'East London',
    'Hyderabad',
    'Indore',
    'Jaipur',
    'Johannesburg',
    'Kimberley',
    'Kochi',
    'Kolkata',
    'Lucknow',
    'Mohali',
    'Mumbai',
    'Nagpur',
    'Navi Mumbai',
    'Port Elizabeth',
    'Pune',
    'Raipur',
    'Rajkot',
    'Ranchi',
    'Sharjah',
    'Visakhapatnam'
]

st.title("IPL Win Probability Predictor")

col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox("Select Batting Team", sorted(teams))

with col2:
    bowling_team = st.selectbox("Select Bowling Team", sorted(teams))

selected_city = st.selectbox("Select Host City", sorted(cities))

target = st.number_input("Target", min_value=1, step=1)
score = st.number_input("Current Score", min_value=0, step=1)
overs = st.number_input("Overs Completed", min_value=0.1, max_value=20.0, step=0.1)
wickets = st.number_input("Wickets Out", min_value=0, max_value=10, step=1)

if st.button("Predict Probability"):
    runs_left = target - score
    balls_left = 120 - int(overs * 6)
    wickets_left = 10 - wickets
    crr = score / overs if overs > 0 else 0
    rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

    input_df = pd.DataFrame({
        'batting_team': [batting_team],
        'bowling_team': [bowling_team],
        'city': [selected_city],
        'runs_left': [runs_left],
        'balls_left': [balls_left],
        'wickets_left': [wickets_left],
        'target': [target],
        'crr': [crr],
        'rrr': [rrr]
    })

    result = pipe.predict_proba(input_df)
    loss = result[0][0]
    win = result[0][1]

    st.header(f"{batting_team} Win Probability: {round(win * 100, 2)}%")
    st.header(f"{bowling_team} Win Probability: {round(loss * 100, 2)}%")