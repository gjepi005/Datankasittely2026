import pandas as pd

def Player_stats(players):
    try:
        df = pd.DataFrame(players)
        df = df.drop(['serial', 'club', 'position'], axis=1)
        return df
    except Exception as e:
        print("Problems with specific player stats: " + {e})

