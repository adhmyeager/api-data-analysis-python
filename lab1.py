import numpy as np
import copy

#1. Create a 1D NumPy array containing the numbers from 10 to 50 (inclusive) with a step of 5.
# x = np.arange(10,50,5)
# print(x)


#2. Create a 4×6 array filled with zeros, then fill its third row (index 2) with the value 99.
# zeroes = np.zeros((4,6))
# print(zeroes)
# x = copy.deepcopy(zeroes)
# x[2][2] = 99
# print(x)


#3. Given the array:arr = np.array([12, 45, 7, 19, 88, 3, 56, 91, 24, 67]) Print all elements that are greater than 50.
# arr = np.array([12, 45, 7, 19, 88, 3, 56, 91, 24, 67])
# print(arr[arr> 50])

#4. Create a 5×5 identity matrix, then change its main diagonal (from top-left to bottom-right) to the values [10, 20, 30, 40, 50].

# x = np.identity(5)
# print(x)
# y = [10, 20, 30, 40, 50]
# y = np.fill_diagonal(x,y)
# print(x)


# 5. Let x = np.arange(1, 21).reshape(4, 5)
# Extract the following using slicing:
# a. The last two rows
# x = np.arange(1, 21).reshape(4, 5)
# print(x[2:4,:])
# b. The third column
# print(x[:,[2]])
# c. The 3×3 submatrix in the top-right corner
# print(x[1:5,2:5])




#6.Given two arrays:
# a = np.array([1, 2, 3, 4]) b = np.array([[10], [20], [30]])
# Compute a + b and explain the shape of the result.
#-->
# a = np.array([1, 2, 3, 4])
# b = np.array([[10],
#               [20],
#               [30]])
# print(a+b)

#the b matrix stretched to match the a then every single elment in both get summed






#7. Normalize the following array to the range [0, 1]:
# data = np.array([150, 220, 90, 300, 180, 45])
#-->
# data = np.array([150, 220, 90, 300, 180, 45])
# data_min = data.min()
# data_max = data.max()
# normalized_data = (data - data_min) / (data_max - data_min)

# print(normalized_data)



#8. Standardize (z-score) the same array from question 7.
# mean = np.mean(data)
# std = np.std(data)
# z-scores = (data - mean) / std
# print(z-scores)



# 9. Given the 2D array:
# Python
# mat =np.array([
# [4, 8, 1, 12],
# [7, 3, 9, 5],
# [11, 2, 6, 10],
# [15, 0, 14, 13]
# ])
# # a. Compute the mean of each row

# mean = np.mean(mat,axis = 1)
# print(mean)
# # b. Compute the sum of each column
# sum_row = np.sum(mat,axis = 1)
# print(sum_row)

# c. Find the maximum value in the entire matrix and its position (row, column)
# max_value = np.max(mat)
# print(max_value)
# pos = np.unravel_index(np.argmax(mat), mat.shape)
# print(pos)

#10. Reshape the array np.arange(36) into a 3D array of shape (3, 4, 3).
# arr = np.arange(36).reshape(3, 4, 3)
# print(arr)


#11. Given arr = np.arange(1, 17).reshape(4, 4) Reverse the order of rows and columns (flip both).
# arr = np.arange(1, 17).reshape(4, 4)
# print(f"the array :{arr}")
# f_arr = np.flip(arr)
# print(f"the flipped :{f_arr}")





# 12. Given: ages = np.array([23, 45, 19, 34, 28, 51, 17, 39]) names "Omar", "Lina", "Khaled", "Nour", "Yara", "Hassan"])

# ages = np.array([23, 45, 19, 34, 28, 51, 17, 39])
# names = np.array(["Ali", "Sara", "Omar", "Lina", "Khaled", "Nour", "Yara", "Hassan"])

# mask = (ages >= 25) & (ages <= 40)
# result_12 = names[mask]

# Using the same ages and names arrays: Replace all ages less than 20 with 20.
# m_ages = ages.copy()
# m_ages[m_ages < 20] = 20
# print( m_ages)

# Create a 6x6 array filled with random integers between 1 and 100 (inclusive).Then set the seed to 123 first.
# np.random.seed(123)
# arr = np.random.randint(1, 101, size=(6, 6))
# print( arr)

# Create an array of 10 random numbers from a normal distribution with mean 100 and standard deviation 15.
# arr = np.random.normal(100, 15, 10)
# print(arr)

#  From the list colors = ["red", "blue", "green", "yellow", "purple"]Randomly select 3 different colors without replacement.
# colors = ["red", "blue", "green", "yellow", "purple"]
# new = np.random.choice(colors, size=3, replace=False)
# print(new)

# Shuffle the numbers from 1 to 20 in place.
# numbers = np.arange(1, 21)
# np.random.shuffle(numbers)
# print(numbers)
