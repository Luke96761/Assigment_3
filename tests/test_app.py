"""AI helped draft these beginner-level tests for the quiz and assigned features."""

import unittest

import app as quiz_app


class QuizAppTests(unittest.TestCase):
    def setUp(self):
        quiz_app.app.config["TESTING"] = True
        self.client = quiz_app.app.test_client()
        self.client.post("/", data={"name": "Test Player"})
        self.client.get("/")
        self.client.get("/quiz")

        with self.client.session_transaction() as quiz_session:
            quiz_session["question_order"] = list(range(len(quiz_app.QUESTIONS)))

    def test_home_page_has_start_link(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Start Quiz", response.data)
        self.assertIn(b"Welcome back, Test Player!", response.data)

    def test_first_visit_asks_for_name(self):
        new_client = quiz_app.app.test_client()
        response = new_client.get("/")

        self.assertIn(b"Enter your name to begin.", response.data)

        new_client.post("/", data={"name": "New Player"})
        response = new_client.get("/")

        self.assertIn(b"Welcome, New Player!", response.data)
        with new_client.session_transaction() as quiz_session:
            self.assertTrue(quiz_session.permanent)

    def test_correct_answer_shows_feedback_and_adds_point(self):
        response = self.client.post(
            "/quiz", data={"action": "answer", "answer": "a"}
        )

        self.assertIn(b"Correct! Well done.", response.data)
        with self.client.session_transaction() as quiz_session:
            self.assertEqual(quiz_session["score"], 1)

    def test_invalid_answer_shows_error_without_advancing(self):
        response = self.client.post(
            "/quiz", data={"action": "answer", "answer": "z"}
        )

        self.assertIn(b"Please choose from the answer options.", response.data)
        self.assertIn(b"Question 1 of 6", response.data)

    def test_multiple_correct_answers_are_supported(self):
        with self.client.session_transaction() as quiz_session:
            quiz_session["question_order"] = [5, 0, 1, 2, 3, 4]

        response = self.client.post(
            "/quiz",
            data={
                "action": "answer",
                "answer": ["a", "b", "d", "e", "f", "g"],
            },
        )
        self.assertIn(b"Correct! Well done.", response.data)

    def test_hint_is_shown_when_requested(self):
        response = self.client.post("/quiz", data={"action": "hint"})

        self.assertIn(b"Its name starts with the letter M.", response.data)

    def test_hint_can_only_be_used_once_in_a_quiz(self):
        self.client.post("/quiz", data={"action": "hint"})
        self.client.post("/quiz", data={"action": "answer", "answer": "a"})
        self.client.post("/quiz", data={"action": "next"})

        response = self.client.get("/quiz")

        self.assertIn(b"You have already used your hint for this quiz.", response.data)
        self.assertNotIn(b"Show Hint", response.data)

    def test_result_redirects_if_quiz_is_not_finished(self):
        response = self.client.get("/result")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, "/quiz")

    def test_result_page_saves_score_history(self):
        with self.client.session_transaction() as quiz_session:
            quiz_session["question_number"] = len(quiz_app.QUESTIONS)
            quiz_session["score"] = 3

        response = self.client.get("/result")

        self.assertIn(b"Your score: 3 out of 6", response.data)
        self.assertIn(b"Well done, Test Player!", response.data)

        home_page = self.client.get("/")
        self.assertIn(b"Welcome back, Test Player!", home_page.data)
        self.assertIn(b"3 out of 6", home_page.data)

        self.client.get("/result")
        with self.client.session_transaction() as quiz_session:
            self.assertEqual(len(quiz_session["score_history"]), 1)

    def test_new_quiz_resets_score_and_hint_but_keeps_history(self):
        with self.client.session_transaction() as quiz_session:
            quiz_session["score"] = 4
            quiz_session["hint_used"] = True
            quiz_session["score_history"] = ["3 out of 6"]

        response = self.client.get("/start")

        self.assertEqual(response.status_code, 302)
        with self.client.session_transaction() as quiz_session:
            self.assertEqual(quiz_session["score"], 0)
            self.assertFalse(quiz_session["hint_used"])
            self.assertEqual(quiz_session["score_history"], ["3 out of 6"])


if __name__ == "__main__":
    unittest.main()
