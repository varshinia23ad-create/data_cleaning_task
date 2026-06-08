import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Global_Superstore2.xlsx")

sales = df.groupby("Category")["Sales"].sum()

sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.savefig("sales_chart.png")

plt.show()