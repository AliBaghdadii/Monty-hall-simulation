# Monty Hall Simulation

## The Monty Hall Problem
The Monty Hall problem is a famous statistical puzzle named after the original host of the game show 'Let's Make a Deal', Monty Hall. In this problem, a contestant is asked to choose one of three doors. Behind one door is a car and behind the other two doors are goats. After the contestant chooses a door, Monty, who knows what’s behind each door, opens another door which has a goat. The contestant is then given the chance to stick with the original choice or switch to the remaining unopened door. The question is: "Is it to the contestant’s advantage to switch his choice?"

## Project Structure
The project has the following directory structure:
```
.
├─ README.md
├─ requirements.txt
└─ src
   └─ monty_hall.py
   └─ app.py (optional)
```
- **src**: This directory contains the Python script (monty_hall.py) for the project.

## Requirements
- Python 3.7 or higher
- Streamlit

## Usage
Add the `src` directory to the `PYTHONPATH` and run the project's Python script with: 

```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)
```

For Streamlit dashboard, run: `streamlit run src/app.py`