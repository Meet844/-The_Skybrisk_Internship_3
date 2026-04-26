import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("netflix_titles.csv")

# Preview
print(df.head())
print(df.info())

# ------------------------
# DATA CLEANING
# ------------------------

# Convert date
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Handle missing
df['country'].fillna("Unknown", inplace=True)
df['rating'].fillna("Unknown", inplace=True)
df['director'].fillna("Not Available", inplace=True)

# ------------------------
# EDA
# ------------------------

# 1. Movies vs TV Shows
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.savefig("type_distribution.png")
plt.show()

# 2. Top 10 Countries
top_countries = df['country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Countries")
plt.savefig("top_countries.png")
plt.show()

# 3. Content added over years
df['year_added'] = df['date_added'].dt.year
sns.countplot(x='year_added', data=df)
plt.xticks(rotation=45)
plt.title("Content Added Per Year")
plt.savefig("year_added.png")
plt.show()

# 4. Ratings distribution
sns.countplot(y='rating', data=df, order=df['rating'].value_counts().index)
plt.title("Ratings Distribution")
plt.savefig("ratings.png")
plt.show()