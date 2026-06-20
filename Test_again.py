def get_top_scorer(players):
    top_score = 0
    top_player = None

    for player in players:
        if player["score"] >= top_score:
            top_score = player["score"]

    return top_player


players = [
    {"name": "Alice", "score": 80},
    {"name": "Bob", "score": 95},
    {"name": "Charlie", "score": 90},
]

print(get_top_scorer(players))
