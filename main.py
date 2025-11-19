import pandas
import matplotlib.pyplot as plt

data = {
    "year": [2019, 2020, 2021, 2022, 2023],
    "income": [10, 12, 15, 8, 5],
    "expense": [7 , 9, 6, 8, 5],
    "save": [3, 4, 2, 3, 3]
}

df = pandas.DataFrame(data)

# Pie chart
labels = ["income", "expense","save"]
values = [df["income"].sum(), df["expense"].sum(), df["save"].sum()]

plt.pie(values, labels=labels, autopct='%1.1f%%')
plt.title("Expense and Income pie chart")
plt.show()
