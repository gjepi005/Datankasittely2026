import pandas as pd
import streamlit as st
from sqlalchemy import create_engine




engine = create_engine("sqlite:///./db/app.db")
def main():
    try:
        data = pd.read_sql("SELECT * FROM Player_Stats", engine)
        st.dataframe(data, width="stretch", height=700)

    except Exception as e:
        print("Problems with streamlit " + {e})

main()