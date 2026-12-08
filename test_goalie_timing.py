from workflow import _infer_goalie_plans


def test_short_starter_pulled_after_fourth_goal():
    game = {"away_team": "Away", "home_team": "Home"}
    shots = {"away": [12, 10, 8, 30]}
    goalies = [
        {"team": "Home", "name": "Brekkin Nelson", "minutes": "45:10", "saves": "23", "goals_against": "1"},
        {"team": "Home", "name": "Piper Lorine", "minutes": "5:50", "saves": "2", "goals_against": "4"},
    ]
    goals = [
        {"team": "Away", "period": period, "elapsed": time}
        for period, time in [("1", "1:00"), ("1", "2:00"), ("1", "4:00"), ("1", "5:50"), ("3", "13:00")]
    ]
    plans = _infer_goalie_plans(game, shots, goals, goalies, ["1", "2", "3"])
    starter, relief = plans["Home"]["stints"]
    assert starter["goalie"]["name"] == "Piper Lorine"
    assert relief["goalie"]["name"] == "Brekkin Nelson"
    assert relief["start_time"] == "11:10"
    assert relief["after_goal"]
    assert starter["shots_faced"] == 6
    goals[3]["elapsed"] = "5:51"
    assert "Home" not in _infer_goalie_plans(game, shots, goals, goalies, ["1", "2", "3"])
