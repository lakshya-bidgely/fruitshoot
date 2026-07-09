import pandas as pd
df = pd.read_csv("pokemon.csv", index_col = "Name")
new_df1 = df.drop(columns = ["Type1"])
print(new_df1)





