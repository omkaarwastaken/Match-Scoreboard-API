from schemas import BallInput

match_data = {
    "score": 0,
    "wickets": 0,
    "balls": 0,
    "batters": {},
    "bowlers": {}
}

def update_match_summary(ball: BallInput):
    match_data["score"] += ball.runs
    match_data["balls"] += 1

    if ball.wicket:
        match_data["wickets"] += 1

    if ball.batter_name not in match_data["batters"]:
        match_data["batters"][ball.batter_name] = {
            "runs": 0,
            "balls": 0,
            "wickets": 0
        }

    match_data["batters"][ball.batter_name]["runs"] += ball.runs
    match_data["batters"][ball.batter_name]["balls"] += 1

    if ball.wicket:
        match_data["batters"][ball.batter_name]["wickets"] += 1

    if ball.bowler_name not in match_data["bowlers"]:
        match_data["bowlers"][ball.bowler_name] = {
            "runs_conceded": 0,
            "balls_bowled": 0,
            "wickets": 0
        }

    match_data["bowlers"][ball.bowler_name]["runs_conceded"] += ball.runs
    match_data["bowlers"][ball.bowler_name]["balls_bowled"] += 1

    if ball.wicket:
        match_data["bowlers"][ball.bowler_name]["wickets"] += 1

def get_top_bowler():

    best_bowler = None
    best_economy_rate = float('inf')

    for bowler in match_data["bowlers"]:

        runs_conceded = match_data["bowlers"][bowler]["runs_conceded"]
        balls_bowled = match_data["bowlers"][bowler]["balls_bowled"]

        if balls_bowled > 0:

            economy_rate = runs_conceded / (balls_bowled / 6)

            if economy_rate < best_economy_rate:
                best_economy_rate = economy_rate
                best_bowler = bowler

    return {
        best_bowler: match_data["bowlers"][best_bowler]
    }

def get_top_batter():

    highest_runs = -1
    best_batter = None

    for batter in match_data["batters"]:

        runs = match_data["batters"][batter]["runs"]

        if runs > highest_runs:
            highest_runs = runs
            best_batter = batter

    return {
        best_batter: match_data["batters"][best_batter]
    }

def run_rate():

    if match_data["balls"] > 0:
        return round((match_data["score"] / (match_data["balls"] / 6)), 2)

    return 0

def get_match_scoreboard():

    return {
        "score": match_data["score"],
        "wickets": match_data["wickets"],
        "overs": round(match_data["balls"] / 6, 1),
        "run_rate": run_rate(),
        "top_batter": get_top_batter(),
        "top_bowler": get_top_bowler()
    }