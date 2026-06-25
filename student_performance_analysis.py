import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

df["Average"] = (df["Math"] + df["Science"] + df["English"]) / 3

print(df)

topper = df.loc[df["Average"].idxmax()]
print("\nTopper:", topper["Name"])

plt.bar(df["Name"], df["Average"])
plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.show()