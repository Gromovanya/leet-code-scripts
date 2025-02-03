class Solution(object):

    def removeElement(self, nums, val):
        while val in nums:
            nums.remove(val)

        return len(nums)


if __name__ == '__main__':
    print(Solution().removeElement([3,2,2,3], 3))