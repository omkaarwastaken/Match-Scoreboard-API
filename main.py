from fastapi import FastAPI
from schemas import BallInput
import input

app = FastAPI(
    title="Match Scoreboard API",
    version="1.0.0"
)

@app.post("/ball_summary")
def ball_summary(ball: BallInput):

    input.update_match_summary(ball)

    summary = (
        f"{ball.bowler_name} bowled to {ball.batter_name}, "
        f"{ball.batter_name} scored {ball.runs} runs, "
        f"{'and got out' if ball.wicket else 'and is not out'}"
    )

    return {
        "summary": summary
    }

@app.get("/match_scoreboard")
def match_scoreboard():
    return input.get_match_scoreboard()

@app.get("/top_batter")
def top_batter():
    return input.get_top_batter()

@app.get("/top_bowler")
def top_bowler():
    return input.get_top_bowler()

@app.get("/run_rate")
def get_run_rate():
    return {"run_rate": input.run_rate()}