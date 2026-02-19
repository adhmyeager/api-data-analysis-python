#1. Load the file students.csv and make sure Score Date is parsed as datetime.

# import pandas as pd

# df = pd.read_csv('students.csv', parse_dates=['Score Date'])





# 2.print the shape, columns list, and data types of the DataFrame.
#-->
# print("Shape (rows, columns):", df.shape)
# print("\nColumns:\n", df.columns.tolist())
# print("\nData Types:\n", df.dtypes)








# •Show the first 7 rows and the last 3 rows.
#-->
# print("First 7 rows:\n", df.head(7))
# print("\nLast 3 rows:\n", df.tail(3))











# •Show how many missing values in each column.

# print(df.isnull().sum())








# •What is the average, minimum, and maximum Grade?


# print(df['Grade'].mean())
# print(df['Grade'].min())
# print(df['Grade'].max())






# •How many unique cities are there? List them.
# city = df['City'].unique()
# print("Number of unique cities:", len(city))
# print("List of cities:", city.tolist())







# •Use value_counts() to show how many students per Subject.

# print(df['Subject'].value_counts())






# •Select only the columns: Name, Grade, Subject, City.

# df_sub = df[['Name', 'Grade', 'Subject', 'City']]
# print(df_sub.head())


# •Show all students who Passed and have Grade ≥ 85.

# p_high = df[(df['Passed'] == True) & (df['Grade'] >= 85)]
# print(p_high[['Name', 'Grade', 'Subject', 'City']])






# •Show students whose Name contains the letter "a" or "A" (case insensitive).


# x = df[df['Name'].str.contains('a', case=False, na=False)]
# print(x[['Name', 'Grade']])



# •Show students in Cairo or Alexandria with Grade < 80.


# x = df[(df['City'].isin(['Cairo', 'Alexandria'])) & (df['Grade'] < 80)]
# print(x[['Name', 'Grade', 'City']])





# •Show students with Grade between 80 and 90 (inclusive).
# x = df[df['Grade'].between(80, 90)]
# print(x[['Name', 'Grade', 'Subject']])







# •Using .loc, change Khaled's grade from 55 to 68.


# df.loc[df['Name'] == 'Khaled', 'Grade'] = 68
# print(df[df['Name'] == 'Khaled'][['Name', 'Grade']])




# •Add a new column Is_Excellent that is True if Grade ≥ 90, False otherwise (vectorized)
# df['Is_Excellent'] = df['Grade'] >= 90
# print(df[['Name', 'Grade', 'Is_Excellent']].head())
