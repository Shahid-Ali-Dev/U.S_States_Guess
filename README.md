# 🗺️ U.S. States Guessing Game

This is an interactive U.S. geography game built with Python and the Turtle graphics library. The objective is to guess all 50 U.S. states by typing their names. As you guess correctly, each state appears in its correct location on the map.

---

## 📸 Preview

![Game Preview](screenshot.png)

---

## 🚀 How It Works

- The game displays a blank U.S. map.
- A prompt asks the user to type the name of a U.S. state.
- If the guess is correct, the state name appears on the map at the correct location.
- The game continues until the user types `Exit` or correctly guesses all 50 states.
- Upon exiting, the game generates a `Missed_states.csv` file containing the names of the states that were not guessed.

---

## 🧠 Features

- 50-state tracking with scoring in the title
- Displays correctly guessed state names on a visual map
- Exports missing states to a `.csv` for further learning
- Real-time graphical feedback using Turtle
- Clean and modular codebase (can be extended)

---


## 📦 Requirements

- Python 3.x
- turtle (built-in)
- pandas

Install dependencies (only pandas required):

```bash
pip install pandas

## 📁 File Structure

