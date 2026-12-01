import pandas as pd

df = pd.read_csv("cleaned_data.csv")
df = df.drop(columns=["unnamed:_0"])

def to_lakhs(x):
    x = str(x).strip().upper().replace(",", "")
    if x.endswith("L"):
        return float(x[:-1])
    if x.endswith("K"):
        return float(x[:-1]) / 100
    try:
        return float(x)
    except ValueError:
        return None

for col in ["avg_salary", "min_salary", "max_salary"]:
    df[col] = df[col].apply(to_lakhs)

df = df.dropna(subset=["avg_salary"])
df.to_csv("final_data.csv", index=False)
print("Rows:", len(df))
print(df.describe().round(2))

print("\n--- Top 10 companies by average salary (at least 20 salary reports) ---")
reliable = df[df["num_of_salaries"] >= 20]
print(reliable.sort_values("avg_salary", ascending=False)
      .head(10)[["company_name", "job_title", "avg_salary", "num_of_salaries"]])

print("\n--- Average salary by job title (titles with 5+ companies) ---")
titles = df.groupby("job_title").agg(
    avg_salary=("avg_salary", "mean"),
    companies=("company_name", "count")
)
print(titles[titles["companies"] >= 5].sort_values("avg_salary", ascending=False)
      .round(2).head(10))

print("\n--- Average salary by minimum experience (years) ---")
print(df.groupby("min_experience")["avg_salary"].agg(["mean", "count"]).round(2))