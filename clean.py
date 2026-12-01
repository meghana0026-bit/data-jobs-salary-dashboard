import pandas as pd

df = pd.read_csv("Data_Science_Jobs_in_India.csv")

# make column names simple: lowercase, no spaces
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# remove duplicate rows and completely empty rows
df = df.drop_duplicates()
df = df.dropna(how="all")

print("Rows after cleaning:", len(df))
print("Columns:", df.columns.tolist())
print("Missing values per column:")
print(df.isnull().sum())

# save the cleaned data as a new file
df.to_csv("cleaned_data.csv", index=False)
print("Saved cleaned_data.csv")