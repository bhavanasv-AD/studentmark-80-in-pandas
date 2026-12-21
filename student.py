import pandas as pd
df = pd.read_excel("student.xlsx")
print(df)
result = df[df["mark"] > 80]
result = result.sort_values(by="mark",ascending=False)
print("\nStudents who scored above 80 in descending order:")
print(result)