class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        zero_count = nums.count(0)
        nums[:] = [i for i in nums if i != 0]
        nums.extend([0] * zero_count)

if __name__ == '__main__':
    Solution().moveZeroes([0,1,0,3,12])
