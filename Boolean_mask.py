import pandas as pd
marks = pd.Series([78,85,92,60,88], index=['A','B','C','D','E'])
print(marks)

#Apply Boolean mask(condition)

mask = marks >= 80
print(mask)

#filter using mask
filtered_marks = marks[mask]
print(filtered_marks)
#ONLY VALUES WHERE CONDITION IS TRUE ARE KEPT

print(marks[marks >= 80])
#ONE LINE

print(marks[(marks >= 80) & (marks < 90)])
#MULTIPLE LINE

marks[marks < 70] = 70
print(marks)