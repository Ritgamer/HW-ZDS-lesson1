import pandas as pd
data = {
    "Name": ["Ravi", "Sita", "John"],
    "Age": [23, 21, 25],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)
print(df)