import streamlit as st
import time

from src.monty_hall import simulate_game

st.title(":zap: Monty Hall Simulation")

st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Monty_open_door.svg/1200px-Monty_open_door.svg.png", width=450)

num_games = st.number_input("Enter number of games to simulate", min_value=1, value=100)

wins_no_switch = 0
wins_switch = 0

col1, col2 = st.columns(2)
col1.subheader("Win Percentage Without Switching")
chart1 = col1.line_chart(x=None, y=None, height=400)
chart1.add_rows([1.0]) # Add a row to ensure the chart y-axis starts at 1
col2.subheader("Win Percentage With Switching")
chart2 = col2.line_chart(x=None, y=None, height=400)
chart2.add_rows([1.0]) # Add a row to ensure the chart y-axis starts at 1

for i in range(num_games):
    num_wins_without_switching, num_wins_with_switching = simulate_game(1)

    wins_no_switch += num_wins_without_switching
    wins_switch += num_wins_with_switching

    chart1.add_rows([wins_no_switch / (i + 1)])
    chart2.add_rows([wins_switch / (i + 1)])

    time.sleep(0.01)
