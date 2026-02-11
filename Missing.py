import pandas as pd
data = pd.Series([10,None,30,None])
print(data)

print(data.isnull())

print(data[data.isnull()])

print(data[data.notnull()])

print(data.fillna(0))

print(data.fillna(data.mean()))

print(data.dropna())

NOTE :
isnull(): detect missing values
notnull(): detect non-missing-values
fillna():fill missing values with a specified value or method
dropna():drop missing values from the data.