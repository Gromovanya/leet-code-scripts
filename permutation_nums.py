from math import factorial

nums = [1, 2, 3]
index_num = len(nums) - 1
fact = 0

while fact < factorial(3):
    print(nums)

    temp_num = nums[index_num]
    nums[index_num] = nums[index_num - 1]
    nums[index_num - 1] = temp_num

    index_num -= 1
    if index_num <= 0:
        index_num = len(nums) - 1

    fact += 1

