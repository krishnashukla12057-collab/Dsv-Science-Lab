import pandas as pd
from pandas import Series

# Q1
sales = Series([120, 150, 180, 210])

# Q2-Q3
marks = Series([72, 81, 69, 90])
print(marks.values)
print(marks.index)

# Q4
temp = Series([28, 31, 30, 29], index=['Mon', 'Tue', 'Wed', 'Thu'])

# Q5
population = Series([35, 42, 31], index=['Delhi', 'Mumbai', 'Jaipur'])
print(population['Jaipur'])

# Q6
score = Series([35, 68, 44, 79, 52])
print(score[score > 50])

# Q7
subjects = Series([76, 83, 91], index=['Physics', 'Chemistry', 'Maths'])
print('Chemistry' in subjects.index)

# Q9
prices = {'Pen': 10, 'Notebook': 55, 'Bag': 700}
price_series = Series(prices)

# Q11-Q13
data = {'A': 10, 'B': 20, 'C': 30}
s = Series(data, index=['A', 'B', 'C', 'D'])
print(pd.isnull(s))
print(pd.notnull(s))

# Q14-Q15
sales.name = 'Monthly Sales'
sales.index.name = 'Month'

# Q16
s = Series([18, 45, 27, 61], index=['P', 'Q', 'R', 'S'])
print(s[s > 30])

# Q17
s = Series([500, 600, 700], index=['East', 'West', 'North'])
print('West' in s)
print(500 in s)

# Q18
city_data = {'Delhi': 80, 'Pune': 65, 'Kochi': 70}
s = Series(city_data, index=['Delhi', 'Kochi', 'Pune', 'Chennai'])
print(s)

# Q19-Q20
s = Series({'W': 5, 'X': 10, 'Y': 15}, index=['W', 'X', 'Y', 'Z'])
print(pd.isnull(s))
print(pd.notnull(s))

# Q21
s1 = Series([10, 20, 30], index=['A', 'B', 'C'])
s2 = Series([1, 2, 3], index=['C', 'A', 'B'])
print(s1 + s2)

# Q22
s1 = Series({'A': 12, 'B': 18})
s2 = Series({'B': 5, 'C': 9})
print(s1 + s2)

# Q23
stock = Series([25, 40, 18], index=['Item1', 'Item2', 'Item3'])
stock_dict = stock.to_dict()
stock2 = Series(stock_dict)
print(stock_dict)
print(stock2)

# Q24
marks_dict = {'Maths': 88, 'Science': 74, 'English': 69, 'History': 81}
s = Series(marks_dict, index=['History', 'English', 'Science', 'Maths'])
print(s[s > 70])

# Q26
north = Series({'Jan': 40, 'Feb': 55, 'Mar': 60})
south = Series({'Feb': 20, 'Mar': 25, 'Apr': 30})
total = north + south
print(total)

# Q27
d = {'Red': 12, 'Blue': 18, 'Green': 24}
labels = ['Green', 'Red', 'Yellow', 'Blue']
result = Series(d, index=labels)
print(result)
print(pd.isnull(result))

# Q28
s = Series([90, 75, 82], index=['Ravi', 'Aman', 'Neha'])
d = s.to_dict()
s2 = Series(d)
print(s2)

# Q29
sales = Series([300, 700, 450, 900], index=['Pen', 'Bag', 'Book', 'Laptop'])
print(sales)
print(sales.values)
print(sales.index)
print(sales['Bag'])
print(sales[sales > 500])
print('Laptop' in sales.index)
print(sales.to_dict())

# Q30
data = {'A': 15, 'B': 35, 'C': 25}
s = Series(data, index=['C', 'A', 'D', 'B'])
s.name = 'Observations'
s.index.name = 'Category'
print(s)
print(s[s > 20])
print(pd.notnull(s))
print(s.name)
print(s.index.name)
