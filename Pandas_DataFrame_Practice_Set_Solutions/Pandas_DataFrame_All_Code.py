import pandas as pd
import numpy as np

# Q1-Q6
student_data = {
    'Name': ['Aman', 'Riya', 'Karan', 'Neha'],
    'Age': [20, 21, 19, 22],
    'City': ['Delhi', 'Mumbai', 'Pune', 'Jaipur']
}
student_df = pd.DataFrame(student_data)
print(student_df)
print(student_df.columns)
print(student_df['Name'])
print(student_df['City'])
name_city_df = student_df[['Name', 'City']]
print(name_city_df)

# Q7-Q8
book_data = {
    'Book': ['Python Basics', 'Data Science', 'Java Guide'],
    'Author': ['A. Sharma', 'R. Verma', 'K. Singh'],
    'Price': [350, 500, 400]
}
book_df = pd.DataFrame(book_data)
book_df['Publisher'] = 'ABC Publications'
print(book_df)

# Q9-Q10
df = pd.DataFrame({'Item': ['A', 'B', 'C', 'D', 'E']})
df['SerialNo'] = np.arange(5)
print(df)
del df['SerialNo']
print(df)

# Q11-Q12
movie_data = {
    'Movie': ['Movie A', 'Movie B', 'Movie C'],
    'Year': [2020, 2022, 2024],
    'Rating': [8.1, 7.5, 8.7]
}
movie_df = pd.DataFrame(movie_data)
movie_new_df = pd.DataFrame(movie_df, columns=['Movie', 'Rating', 'Director'])
print(movie_new_df)

# Q13-Q14
city_series = pd.Series(['Delhi', 'Mumbai'], index=[0, 3])
branch_df = pd.DataFrame(index=range(4))
branch_df['Branch'] = city_series
print(branch_df)

# Q15: Copy a table before running this line.
# copied_df = pd.read_clipboard()

# Q16-Q21
employee_data = {
    'Employee': ['Asha', 'Rahul', 'Meena', 'Vikas', 'Tina'],
    'Department': ['HR', 'IT', 'Sales', 'IT', 'Finance'],
    'Experience': [2, 5, 3, 7, 4]
}
employee_df = pd.DataFrame(employee_data)
employee_subset = employee_df[['Employee', 'Experience']]
print(employee_subset)
print(employee_df['Department'])
print(employee_df.columns)
employee_df['Office'] = 'Head Office'
print(employee_df)
employee_df['Office'] = np.arange(5)
print(employee_df)
office_names = pd.Series(['Delhi', 'Mumbai', 'Pune'], index=[0, 2, 4])
employee_df['Office'] = office_names
print(employee_df)
del employee_df['Office']
print(employee_df)

# Q22
product_data = {
    'Product': ['Pen', 'Notebook', 'Bag'],
    'Category': ['Stationery', 'Stationery', 'Accessories'],
    'Price': [10, 55, 700]
}
product_df = pd.DataFrame(product_data)
reordered_df = product_df[['Price', 'Product', 'Category']]
print(reordered_df)

# Q23
source = {'Name': ['Aman', 'Riya'], 'Age': [20, 21], 'City': ['Delhi', 'Pune']}
new_df = pd.DataFrame(source, columns=['Name', 'Age', 'City', 'Marks'])
print(new_df)

# Q24
marks_df = pd.DataFrame({'Name': ['Aman', 'Riya'], 'Total Marks': [85, 92]})
print(marks_df['Total Marks'])

# Q25: Copy a table before running these lines; replace names with real columns.
# copied_df = pd.read_clipboard()
# print(copied_df.columns)
# selected_df = copied_df[['Column1', 'Column2', 'Column3']]

# Q26
course_data = {
    'Student': ['Aman', 'Riya', 'Karan', 'Neha', 'Isha'],
    'Course': ['Python', 'Java', 'SQL', 'Python', 'Java'],
    'Score': [85, 90, 78, 88, 92]
}
course_df = pd.DataFrame(course_data)
print(course_df.columns)
print(course_df['Student'])
student_score_df = course_df[['Student', 'Score']]
course_df['Batch'] = '2026'
print(course_df)

# Q27
travel_df = pd.DataFrame({
    'Destination': ['Delhi', 'Agra', 'Jaipur', 'Goa', 'Manali']
})
travel_df['Code'] = np.arange(5)
print(travel_df)
codes = pd.Series([101, 104], index=[1, 4])
travel_df['Code'] = codes
print(travel_df)

# Q28
school_data = {
    'Student': ['Aman', 'Riya', 'Karan'],
    'Class': [10, 10, 9],
    'Section': ['A', 'B', 'A']
}
school_df = pd.DataFrame(school_data)
school_new_df = pd.DataFrame(
    school_df,
    columns=['Student', 'Class', 'Section', 'House']
)
print(school_new_df)
school_new_df['House'] = 'Red House'
print(school_new_df)

# Q29
inventory_data = {
    'Item': ['Pen', 'Book', 'Bag', 'Pencil'],
    'Quantity': [100, 50, 20, 80],
    'Price': [10, 60, 700, 5]
}
inventory_df = pd.DataFrame(inventory_data)
stock_series = pd.Series([15, 40], index=[1, 3])
inventory_df['Available'] = stock_series
print(inventory_df)
del inventory_df['Available']
print(inventory_df)

# Q30: Copy a table with suitable columns before running these lines.
# lab_df = pd.read_clipboard()
# print(lab_df)
# print(lab_df.columns)
# print(lab_df['Name'])
# print(lab_df['Total Marks'])
# small_df = lab_df[['Name', 'Total Marks', 'City']]
# lab_df['Status'] = 'Checked'
# del lab_df['Status']
