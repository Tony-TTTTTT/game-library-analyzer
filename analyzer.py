import pandas as pd

df = pd.read_csv("games.csv")
backlog = df[df["hours_played"] == 0]
sum_backlog = len(backlog)
total_backlog = (backlog["price"]).sum()
valid_options =  ["1", "2" , "3", "4", "5", "6", "7", "8", "9"]
choice = ''
while choice not in valid_options:
    choice = input ("Choose what you want to get a report\n 1. Total number of games \n 2.Total money played across all games \n 3. Total hours played across all games \n 4. List of unplayed game titles \n 5. Games are unplayed \n 6. Total money sitting unplayed \n 7. First 5 rows of the table \n 8. Top 3 best-value games \n 9. Top 3 worst-value games \n Input: ").strip()

    if choice not in valid_options:
        print ("Please choose from the list!")

played_games = df[df["hours_played"] > 0].copy()
played_games["cost_per_hour"] = played_games["price"] / played_games["hours_played"]
best_value = played_games.sort_values("cost_per_hour")
worst_value = played_games.sort_values("cost_per_hour", ascending=False)

match choice:
    case"1":
        print("=== Total number of games ===")
        print(len(df["title"]))
    case "2":
        print("=== Total money played across all games ===")
        print(f"${round(sum(df['price']), 2)}")
    case "3":
        print("=== Total hours played across all games ===")
        print(f"{sum(df['hours_played'])} hours")
    case "4":
        print("=== List of unplayed game titles ===")
        print(backlog["title"])
    case "5":
        print("=== Games are unplayed ===")
        print (sum_backlog)
    case "6":
        print("=== Total money sitting unplayed ===")
        print (f"${round(total_backlog, 2)}")
    case  "7":
        print ("===First 5 rows of the table===")
        print (df.head(5))
    case "8":
        print("=== Top 3 best-value games ===")
        print(best_value["title"].head(3))
    case "9":
        print("=== Top 3 worst-value games ===")
        print(worst_value["title"].head(3))


