import pandas as pd

df_math = pd.read_csv("student_data/student-mat.csv", sep=";")
df_por = pd.read_csv("student_data/student-por.csv", sep=";")

print(df_math.head())
print(df_por.head())

# merge the two datasets
df_merged = pd.merge(
    df_math,
    df_por,
    on=[
        "school",
        "sex",
        "age",
        "address",
        "famsize",
        "Pstatus",
        "Medu",
        "Fedu",
        "Mjob",
        "Fjob",
        "reason",
        "nursery",
        "internet",
    ],
    how="inner",
)

print(df_merged.head())

# save the merged dataset
