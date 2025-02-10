class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate, count = None, 0

        for num in nums:
            if count == 0:
                candidate = num
                count = 1
            elif num == candidate:
                count += 1
            else:
                count -= 1
        print(candidate)
        if nums.count(candidate) > len(nums) // 2:
            return candidate
        else:
            return None

if __name__ == '__main__':
    print(Solution().majorityElement([2,2,1,1,3,1,2,2]))
