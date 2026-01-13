import json
import pandas as pd

with open("Day 4 - JSON/users_en.json") as file:
    response = {"statuse": "success", "code": 200, "data": json.load(file)}

if response["statuse"] != "success" or response["code"] != 200:
    raise Exception("API request fail!")
data_file = pd.DataFrame(response["data"])

df_exploded = data_file.explode("skills")
print(df_exploded.head())

df_exploded.to_csv("Day 4 - JSON/exploded by skills.CSV")
