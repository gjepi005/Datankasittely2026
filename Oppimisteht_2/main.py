from Api.fetch_data import clear_database ,Save_Player_stats, main as fetch_data
import pandas as pd
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from db.models import Player
from Data_Analysis.Analysis import Player_stats, Avarage, Trend
from config import DATABASE_URL
from streamlit_app.app import main as streamlit

def main():
    try:   
        #Clear database just in case and after that fetch new data
        clear_database()
        fetch_data()

        #otetaan yhteys tietokantaan ja luodaan sessio
        engine = create_engine(DATABASE_URL)
        Session = sessionmaker(bind=engine)
        session = Session()

        #otetaan data tietokannasta
        data = pd.read_sql_query(
        session.query(Player).statement,
        session.bind
        )

        #original data
        print(data)
        print("___________________")
        player_statData = Player_stats(data)
        print(player_statData)
       #tallennetaan pelaajan yksilö data tietokantaan
        print("SAVING DATA")
        Save_Player_stats(player_statData)

        print("AVARAGE")
        Avarage(player_statData)

        print("TREND")
        Trend(player_statData)
        #suljetaan yhteys
        session.close()
        
    except Exception as e:
        print({e})

    #jos ajetaan suoraan koodi tämän avulla def main käynnistyy
if __name__ == "__main__":
    main()