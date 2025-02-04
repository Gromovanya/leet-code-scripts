class Solution(object):
    def searchInsert(self, nums, target):
        # left, right = 0, len(nums) - 1
        # while left <= right:

        min_variance = float('inf')
        result = 0


        for index_num in range(len(nums)):
            if nums[index_num] == target:
                return index_num
            elif nums[index_num] > target:
                return index_num
        else:
            result = len(nums) if target > nums[0] else result
        return result

if __name__ == '__main__':
    print(Solution().searchInsert([1,3], 2))
