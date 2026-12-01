from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from db.models import Player, Player_Stats, Base
from config import DATABASE_URL, DATA_PATH

engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(bind=engine)

def clear_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

def main():
    try:
        CSV_PATH = Path(__file__).resolve().parent / "goals.csv"
        df = pd.read_csv(CSV_PATH) 
        data = df.to_dict("records")
        session = SessionLocal()
        for u in data:
            player = Player(
                serial=u["serial"],
                player_name=u["player_name"],
                club=u["club"],
                position=u["position"],
                goals=u["goals"],
                right_foot=u["right_foot"],
                left_foot=u["left_foot"],
                headers=u["headers"],
                others=u["others"],
                inside_area=u["inside_area"]
            )
            session.merge(player)  
            
        session.commit()
        session.close()
        print("Players inserted from csv into database.")
    except Exception as e:
        print(f"Problem while fetching user data {e}")

def Save_Player_stats(Players):
    try:
        data = Players.to_dict("records")
        session = SessionLocal()
        for u in data:
            player_stats = Player_Stats(
                player_name=u["player_name"],
                goals=u["goals"],
                right_foot=u["right_foot"],
                left_foot=u["left_foot"],
                headers=u["headers"],
                others=u["others"],
                inside_area=u["inside_area"]
            )
            session.merge(player_stats)  
                
        session.commit()
        session.close()
        print("Player stats added to db")
    except Exception as e:
        print(f"Problem while saving player stats {e}")


if __name__ == "__main__":
    main()