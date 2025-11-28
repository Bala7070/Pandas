import pandas as pd

#CSV

df = pd.read_csv("data.csv.csv")
#print(df)
# print(df.to_string())

#selection by column
# print(df["value1"].to_string())
# print(df["value2"].to_string())
# print(df["category"].to_string())
# print(df[["value1","value2","category"]].to_string())


#selection by rows
print(df.loc[20:35, ["value1","category"]])



#json

# df = pd.read_json("data1.json")
# print(df.to_string)