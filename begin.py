# series in pandas 1-dimensional labelled array- single colummn spreadsheet/single column

import pandas as pd
# data = [100, 102, 104]

#model 1
# series = pd.Series(data)
# print(series)

#model 2 index location
# series = pd.Series(data, index = ["a","b","c"])
# print(series.loc["a"])

#model 3 change of value
# series = pd.Series(data, index = ["a","b","c"])
# series.loc["a"] = 200
# print(series)

#model 4 intezer value of index
# series = pd.Series(data, index = ["a", "b", "c"])
# print(series.iloc[1])

#model 5 greater than or less than values
# data = [100, 102, 104, 200, 400]
# series = pd.Series(data, index = ["a","b","c","d","e"])
# print(series[series < 200])

#model 6 dictonary

calories = {"day1":1750,
            "day2":250,
            "day3":350}
series = pd.Series(calories)
# print(series.loc["day2"])

# series.loc["day3"] += 500
# print(series)

print(series[series < 700])