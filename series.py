import pandas as pd
df = pd.read_excel('Student_Performance_Dataset.xlsx')
print(df)

# Accessing a single column as Series
math_scores = df['MathScore']
print("Math Scores (Series):")
print(math_scores)

#Selecting multiple coloumns 
subset = df[['Name','MathScore','ScienceScore']]
print("Selected Columns:")
print(subset)

#check datatype
print("DataFrame type:",type(df))
print("Series type:",type(math_scores))

s = pd.Series([10,20,30,40])
print(s)

#custom index

marks = pd.Series([85,90,78], index=['Math','Science','English'])
print(marks) 
print(marks.iloc[0])

print(marks.iloc[1])

# SLICING - Using iloc to slice first 5 rows (position-based slicing)
print("First 5 records (Position-based Slicing using iloc):")
print(df.iloc[1:5])
print(df.iloc[0:2, 0:2])  # Rows 0–2, Columns 0–1
print(df.iloc[2, 1])  # Row 2, Column 1

# Example: Selecting first 5 rows (assuming labels are 0 to N)
print("First 5 records (Label-based Slicing using loc):")
print(df.loc[0:4])

# Access the row where Name is 'Meena'
meena_row = df.loc[df['Name'] == 'Meena']
print(meena_row)

numbers = [1, 2, 3, 4]

result = list(map(lambda x: x * 2, numbers))
print(result)

import pandas as pd

marks = pd.Series([50, 65, 80, 90])

result = marks.apply(lambda x: x + 5)
print(result)










