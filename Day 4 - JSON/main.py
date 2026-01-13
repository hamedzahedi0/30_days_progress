import pandas as pd

df = pd.read_json("Day 4 - JSON/users_en.json")

senior_users = df[df["experience_years"] >= 5]
senior_users.to_csv("Day 4 - JSON/senior_users.csv", index=False)

print(senior_users)
