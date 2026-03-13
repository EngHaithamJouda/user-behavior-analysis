
import pandas as pd

data = pd.read_csv("user_activity.csv")

print("Average Time Spent:")
print(data["time_spent"].mean())

print("\nMost Visited Pages:")
print(data["page"].value_counts())
