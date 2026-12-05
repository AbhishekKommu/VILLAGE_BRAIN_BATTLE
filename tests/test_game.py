from app.services import scoring_service


def test_scoring_wrong_answer_is_zero():
    assert scoring_service.calculate(False, 10, 15) == 0


def test_scoring_fast_answer_gets_bonus():
    assert scoring_service.calculate(True, 15, 15) == 150
    assert scoring_service.calculate(True, 0, 15) == 100


def test_questions_hide_answers(logged_in):
    data = logged_in.get("/api/questions?count=5").get_json()
    assert len(data) == 5
    assert all("correct" not in q for q in data)


def test_answer_and_finish(logged_in):
    q = logged_in.get("/api/questions?count=1").get_json()[0]
    r = logged_in.post("/api/answer", json={"question_id": q["id"], "choice": 0, "time_left": 10}).get_json()
    assert "correct_index" in r
    assert logged_in.post("/api/finish", json={"points": 120, "correct": 1, "total": 1}).get_json()["saved"]
    board = logged_in.get("/api/leaderboard").get_json()
    assert board[0]["username"] == "ravi" and board[0]["points"] == 120
