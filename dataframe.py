#dataframes =tabular data structure like excel

import pandas as pd
data = {
    "name": ["bala","pras","rk"],
    "age":[20,21,22]
    }
df = pd.DataFrame(data, index=["employee1", "employee2", "employee3"])
#add new coloumn
df["job"] = ["cook","n/a","cashier"]
#add new rows
#dictionary
new_row =pd.DataFrame([{"name":"hani","age":50,"job":"engineer"},
                       {"name":"krupa","age":55,"job":"manager"}], 
                       index = ["employee4", "employee5"])
df = pd.concat([df,new_row])

print(df)