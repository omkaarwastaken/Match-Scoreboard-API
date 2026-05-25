from pydantic import BaseModel

class BallInput(BaseModel):
    batter_name: str
    bowler_name: str
    runs: int
    wicket: bool = False