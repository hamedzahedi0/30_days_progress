import json
import pandas as pd
import sqlite3

with open("Day 4 - JSON/users_en.json") as file:
    data = json.load(file)

data_file = pd.DataFrame(data)
active_users = data_file[data_file["is_active"] == True]  # noqa: E712
senior_users = active_users[active_users["experience_years"] >= 5]
exploded_seniors = senior_users.explode("skills")

conn = sqlite3.connect("Day 4 - JSON/users.db")
exploded_seniors.to_sql("senior_users", con=conn, if_exists="replace", index=False)
print("SQL sever create: senior_users in users.db")

sql_df = pd.read_sql("SELECT * from senior_users", conn)
print(sql_df.head())

conn.close()
