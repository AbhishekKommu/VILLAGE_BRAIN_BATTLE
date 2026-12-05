from ..extensions import db


class Question(db.Model):
    __tablename__ = "questions"

    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(300), nullable=False)
    option_a = db.Column(db.String(120), nullable=False)
    option_b = db.Column(db.String(120), nullable=False)
    option_c = db.Column(db.String(120), nullable=False)
    option_d = db.Column(db.String(120), nullable=False)
    correct_index = db.Column(db.Integer, nullable=False)  # 0..3
    category = db.Column(db.String(40), default="General")
    difficulty = db.Column(db.String(10), default="easy")

    @property
    def options(self):
        return [self.option_a, self.option_b, self.option_c, self.option_d]

    def to_dict(self, include_answer=False):
        data = {
            "id": self.id,
            "text": self.text,
            "options": self.options,
            "category": self.category,
            "difficulty": self.difficulty,
        }
        if include_answer:
            data["correct"] = self.correct_index
        return data
