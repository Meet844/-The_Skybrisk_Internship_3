import pandas as pd

df = pd.read_csv("churn.csv")
print(df.head())
print(df.info())
print(df.describe())
import seaborn as sns
import matplotlib.pyplot as plt
sns.countplot(x='Churn', data=df)
plt.title("Churn Distribution")
plt.show()
sns.countplot(x='Contract', hue='Churn', data=df)
plt.title("Contract vs Churn")
plt.show()
sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
plt.title("Monthly Charges vs Churn")
plt.show()
plt.figure(figsize=(10,6))
numeric_df = df.select_dtypes(include=['number'])

plt.figure(figsize=(10,6))
sns.heatmap(numeric_df.corr(), cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()
plt.savefig("churn_distribution.png", bbox_inches='tight')
plt.savefig("contract_vs_churn.png", bbox_inches='tight')
plt.savefig("monthlycharges_boxplot.png", bbox_inches='tight')
plt.savefig("heatmap.png", bbox_inches='tight')