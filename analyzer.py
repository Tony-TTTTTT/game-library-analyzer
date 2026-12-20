import pandas as pd

df = pd.read_csv("games.csv")
backlog = df[df["hours_played"] == 0]
sum_backlog = len(backlog)
total_backlog = (backlog["price"]).sum()

print("=== Total number of games ===")
print(len(df["title"]))
print("=== Total hours played across all games ===")
print(f"${sum(df['price'])}")
print("=== Total hours played across all games ===")
print(f"${sum(df['hours_played'])}")
print("=== list of unplayed game titles ===")
print(backlog["title"])
print("=== games are unplayed ===")
print (sum_backlog)
print("=== Total money sitting unplayed ===")
print (f"${total_backlog}")

print("=== Test ===")
played = df[df["hours_played"] > 0].copy()
print (len(played))