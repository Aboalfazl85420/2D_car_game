"""
Author: ALDA 1405.9.27
"""


from pathlib import Path
import json

TOP_SCORE = Path("Score.json")


class SaveScore:
    def __init__(self):
        self.top_score = self._load()


    def _load(self):
        if not TOP_SCORE.exists():
            with open(TOP_SCORE, 'a') as file:
                json.dump({"score": 0}, file)
            return {'score': 0}
        else:
            with open(TOP_SCORE, 'r') as file:
                return json.load(file)

    def _save(self, data):
        with open(TOP_SCORE, "w") as file:
            json.dump(data, file)

    def is_greeter(self, player_score):
        if player_score > self.top_score['score']:
            self._save({"score": player_score})
            self.top_score = {"score": player_score}
