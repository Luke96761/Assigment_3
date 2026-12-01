# Quiz Game

This Flask app uses the Avengers questions from Assignment 1. New players enter
their name. The app remembers the name and completed scores in the browser
session for up to 30 days. Players can use one hint per quiz.

## Start the app

In a terminal opened in this folder, run:

```text
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser. Press Ctrl+C to stop the app.
Score history stays in the browser session for up to 30 days. Clearing the
browser session also clears the saved name and scores.

## Change the questions

Questions are in `avengers_questions.json`. You can edit the question text,
options, correct answer letters, hints, and explanations there.

## Run the tests

Run this command from the project folder:

```text
python -m unittest discover -s tests
```

`REQUIREMENTS.md` explains how the app meets the assignment requirements.
`AI_USE.md` explains how AI helped with this project.

The app is for local practice. Before publishing it online, change the secret
key in `app.py` and turn off debug mode.
