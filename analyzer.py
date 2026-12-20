import pandas as pd

df = pd.read_csv("games.csv")
backlog = df[df["hours_played"] == 0]
sum_backlog = len(backlog)
total_backlog = (backlog["price"]).sum()

print("=== list of unplayed game titles ===")
print(backlog["title"])
print("=== games are unplayed ===")
print (sum_backlog)
print("=== Total money sitting unplayed ===")
print (total_backlog)

dataFrame = df[df["hours_played"] >= 0].copy()
print (dataFrame)