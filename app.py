import json
import random
from datetime import timedelta

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
app.permanent_session_lifetime = timedelta(days=30)

# AI assistance: Copilot helped adapt my Assignment 1 quiz to Flask.
# I asked for beginner-level code, name and score history, and one hint per quiz.
with open("avengers_questions.json", encoding="utf-8") as question_file:
    QUESTIONS = json.load(question_file)["questions"]


def start_quiz():
    # AI helped write this setup for shuffled questions and a fresh quiz.
    question_order = list(range(len(QUESTIONS)))
    random.shuffle(question_order)

    session["question_order"] = question_order
    session["question_number"] = 0
    session["score"] = 0
    session["answered"] = False
    session["was_correct"] = False
    session["hint_used"] = False
    session["hint_shown"] = False
    session["score_saved"] = False


@app.route("/", methods=["GET", "POST"])
def home():
    # AI helped write this route for the assigned name and score-history feature.
    error = None

    if request.method == "POST":
        user_name = request.form.get("name", "").strip()

        if user_name == "":
            error = "Please enter your name."
        else:
            session["user_name"] = user_name
            session["score_history"] = []
            session["new_user"] = True
            session.permanent = True
            return redirect(url_for("home"))

    if "user_name" not in session:
        return render_template("index.html", error=error)

    session.permanent = True
    welcome_back = not session.get("new_user", False)
    session["new_user"] = False

    return render_template(
        "index.html",
        user_name=session["user_name"],
        score_history=session.get("score_history", []),
        welcome_back=welcome_back,
    )


@app.route("/start")
def new_quiz():
    if "user_name" not in session:
        return redirect(url_for("home"))

    start_quiz()
    return redirect(url_for("quiz"))


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    # AI helped adapt Assignment 1 answer checking and hints for Flask forms.
    if "user_name" not in session:
        return redirect(url_for("home"))

    if "question_order" not in session:
        start_quiz()

    if session["question_number"] >= len(QUESTIONS):
        return redirect(url_for("result"))

    question_number = session["question_number"]
    question_index = session["question_order"][question_number]
    question = QUESTIONS[question_index]
    answer_texts = []
    answer_labels = []
    for option in question["options"]:
        answer_labels.append(option["label"])
        if option["label"] in question["correct_answers"]:
            answer_texts.append(option["text"])
    correct_answer_text = ", ".join(answer_texts)
    error = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "answer":
            selected_answers = request.form.getlist("answer")
            valid_answer = len(selected_answers) > 0

            for answer in selected_answers:
                if answer not in answer_labels:
                    valid_answer = False
                if selected_answers.count(answer) > 1:
                    valid_answer = False

            if session["answered"]:
                error = "You have already answered this question."
            elif not valid_answer:
                error = "Please choose from the answer options."
            else:
                correct_answers = question["correct_answers"][:]
                # Sorting lets the player choose correct answers in any order.
                selected_answers.sort()
                correct_answers.sort()
                session["was_correct"] = selected_answers == correct_answers
                session["answered"] = True

                if session["was_correct"]:
                    session["score"] += 1

        elif action == "hint":
            if not session["answered"] and not session["hint_used"]:
                session["hint_used"] = True
                session["hint_shown"] = True
        elif action == "next":
            if not session["answered"]:
                error = "Please answer the question before continuing."
            else:
                session["question_number"] += 1
                session["answered"] = False
                session["was_correct"] = False
                session["hint_shown"] = False

                if session["question_number"] == len(QUESTIONS):
                    return redirect(url_for("result"))

                return redirect(url_for("quiz"))
        else:
            error = "Please submit an answer to continue."

    return render_template(
        "quiz.html",
        question=question,
        question_number=question_number + 1,
        total_questions=len(QUESTIONS),
        answered=session["answered"],
        was_correct=session["was_correct"],
        hint_used=session["hint_used"],
        hint_shown=session["hint_shown"],
        correct_answer_text=correct_answer_text,
        error=error,
    )


@app.route("/result")
def result():
    if "question_order" not in session:
        return redirect(url_for("home"))

    if session["question_number"] < len(QUESTIONS):
        return redirect(url_for("quiz"))

    # Save the score once so refreshing this page does not repeat it.
    if not session.get("score_saved", False):
        score_history = session.get("score_history", [])
        score_history.append(
            str(session["score"]) + " out of " + str(len(QUESTIONS))
        )
        session["score_history"] = score_history
        session["score_saved"] = True

    return render_template(
        "result.html",
        user_name=session["user_name"],
        score=session["score"],
        total_questions=len(QUESTIONS),
    )


if __name__ == "__main__":
    app.run(debug=True)
