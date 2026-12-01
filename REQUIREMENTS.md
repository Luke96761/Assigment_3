# Assignment Requirements Checklist

The quiz questions are from Assignment 1 and are stored in
`avengers_questions.json`. This app implements individual requirements **1
(user identification and score history)** and **5 (hint system)**.

## Functional requirements

1. **User interface:** The home page asks a new player for their name. The quiz
   page shows a question and answer choices. The result page shows the score.
2. **Question display:** The app shuffles the questions and shows one at a time.
3. **Answer submission and feedback:** The app checks submitted choices. It
   supports both one-answer and select-all questions, then shows feedback and
   an explanation.
4. **Data management:** Questions are stored in `avengers_questions.json`.
   Flask's session stores the player's name, quiz progress, and score history.
5. **Backend:** `app.py` provides the `/`, `/start`, `/quiz`, and `/result`
   routes. HTML pages are in `templates/`.
6. **Score tracking:** Correct answers add one point. The result page shows the
   score, and the home page shows completed scores.
7. **Error handling and validation:** The app asks for a name, rejects invalid
   answers, and requires an answer before moving to the next question.

## Non-functional requirements

1. **User-friendliness:** Pages use clear text and show whether answers are
   correct.
2. **Documentation:** `README.md` explains how to run the app.
3. **Performance:** The small question list is loaded from a local JSON file;
   the app does not need a database.
4. **Quality assurance:** `tests/test_app.py` checks names, score history,
   hints, answer checking, and routes. Run tests with
   `python -m unittest discover -s tests`.
5. **Maintainability:** Python code, question data, HTML, CSS, and tests are in
   separate files.

## Individual requirement 1: User name and score history

- On a first visit, the home page asks for a name.
- The name and completed scores are saved in a Flask session cookie for up to
  30 days.
- Returning players see a welcome-back message and their score history.
- The score is saved when the result page is opened. Refreshing that page does
  not add the same score again.
- Clearing the browser session removes the saved name and history.

## Individual requirement 5: Hint system

- A player can show a hint while answering a question.
- Only one hint can be used during a quiz.
- The hint counter resets when a new quiz starts.

## Other listed features

- The app also shows colored correct/incorrect feedback, explanations, and a
  basic mobile layout.
- A leaderboard, timer, difficulty selection, category selection, progress
  bar, and missed-question review are not included.

Before putting the app online, change the secret key in `app.py` and turn off
debug mode.
