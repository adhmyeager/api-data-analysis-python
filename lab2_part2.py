# 1. Fill missing Grade values with the average Grade
# avg_grade = df['Grade'].mean()
# df['Grade'].fillna(avg_grade, inplace=True)
# print(avg_grade)
# print(df[['Name', 'Grade']])

# 2. Fill missing Score Date values with the most common date (mode)
# mode_date = df['Score Date'].mode()[0]
# df['Score Date'].fillna(mode_date, inplace=True)
# print( mode_date)
# print(df[['Name', 'Score Date']])





# 3. Add a new column Final_Grade = Grade + 5 (bonus points)
df['Final_Grade'] = df['Grade'] + 5
print("Added Final_Grade:")
print(df[['Name', 'Grade', 'Final_Grade']])

# 4. Create column Grade_Category using pd.cut


# x = [0, 68, 87, 89, 63]
# labels = ['Fail', 'Average', 'Good', 'Excellent']
# df['Grade_Category'] = pd.cut(df['Grade'], bins=bins, labels=labels, right=True)
# print(df[['Name', 'Grade', 'Grade_Category']])


# 5. Remove the column Student ID
# df.drop('Student ID', axis=1, inplace=True)
# print(df.columns.tolist())

# 6. Keep only students who Passed
# df = df[df['Passed'] == True].copy()
# print(df[['Name', 'Passed']])

# 7. Sort the DataFrame by Grade descending
# df_sorted_grade = df.sort_values('Grade', ascending=False)
# print(df_sorted_grade[['Name', 'Grade']])

# 8. Sort by City ascending, then inside each city sort by Grade descending


# df_sorted_city_grade = df.sort_values(['City', 'Grade'], ascending=[True, False])
# print(df_sorted_city_grade[['Name', 'City', 'Grade']])

# 9. Add column Rank that ranks students by Grade (1 = highest, ties = 'min')
# df['Rank'] = df['Grade'].rank(method='min', ascending=False).astype(int)
# print(df[['Name', 'Grade', 'Rank']].sort_values('Rank'))

# 10. Show the top 4 students with the highest grades (nlargest)
# x = df.nlargest(4, 'Grade')[['Name', 'Grade']]
# print(x)

# 11. Show the 3 youngest students (nsmallest on Age)
# x = df.nsmallest(3, 'Age')[['Name', 'Age']]
# print(x)

# 12. Find the student(s) with the highest Grade and show their Name and Grade
# max_grade = df['Grade'].max()
# top_students = df[df['Grade'] == max_grade][['Name', 'Grade']]
# print(top_students)

# 13. After filling missing grades, recalculate the average Grade per Subject
# x = df.groupby('Subject')['Grade'].mean()
# print(x)

# 14. Create new column City_Avg that shows the average grade of each student's city (using transform)
# df['City_Avg'] = df.groupby('City')['Grade'].transform('mean')
# print(df[['Name', 'City', 'Grade', 'City_Avg']])

# 15. Show the subject with the highest average grade
# best_subject = avg_grade_per_subject.idxmax()
# best_avg = avg_grade_per_subject.max()
# print(f"Subject with highest average grade: {best_subject} ({best_avg:.2f})")
