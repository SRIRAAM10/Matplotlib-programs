
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")
df = df.drop_duplicates()

df = df.groupby("city")["marks"].mean().reset_index()

plt.bar(df["city"], df["marks"], color="blue", edgecolor="black")
plt.xlabel("City")
plt.ylabel("Marks")
plt.title("Marks")
plt.show()
