import pandas as pd

arr = [1, 2, 2.4, "hello", 3, 1, 2]
data = "https://raw.githubusercontent.com/datasciencedojo/datasets/refs/heads/master/titanic.csv"
df = pd.read_csv(data)

print(df[["Name", "Age"]])