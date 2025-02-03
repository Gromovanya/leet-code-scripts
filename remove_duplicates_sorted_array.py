class Solution(object):

    def removeDuplicates(self, nums):
        index_num = 0

        while index_num < len(nums):
            if (index_num < len(nums) - 1 and nums[index_num] == nums[index_num + 1] or
                    index_num > 0 and nums[index_num] == nums[index_num - 1]):
                print(1)
                nums.remove(nums[index_num])
            else:
                index_num += 1

        return len(nums), nums


if __name__ == '__main__':
    print(Solution().removeDuplicates([0,0,1,1,1,2,2,3,3,4]))