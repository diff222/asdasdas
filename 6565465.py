def sum_of_squares(numbers):
    return sum(n**2 for n in numbers)

nums = [50, 500, 5000]
result = sum_of_squares(nums)
print(result)