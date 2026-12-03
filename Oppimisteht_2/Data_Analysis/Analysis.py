import pandas as pd
from collections import Counter

def Player_stats(players):
    try:
        df = pd.DataFrame(players)
        df = df.drop(['serial', 'club', 'position'], axis=1)
        return df
    except Exception as e:
        print("Problems with specific player stats: " + {e})

def Avarage(Data):
    try:
        df = pd.DataFrame(Data)
        
        goal_avarage = df["goals"].mean()
        print("Maalien keskiarvo: " + str(goal_avarage))
        

        return df
    except Exception as e:
        print("Problems with avarage goals: " + {e})

def Trend(Data):
    try:
        df = pd.DataFrame(Data)
    
        counts = Counter()
        for count in df["goals"]:
            counts[count] += 1

        print(str(counts))

    except Exception as e:
        print("Problems with Trend data: " + {e})