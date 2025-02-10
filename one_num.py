class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        for num in nums:
            if nums.count(num) == 1:
                return num


if __name__ == '__main__':
    print(Solution().singleNumber([1,2,1]))