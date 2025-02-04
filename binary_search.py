class Solution(object):
    def binarySearch(self, nums, search_val):
        left_mark, right_mark = 0, len(nums) - 1

        while left_mark <= right_mark:
            mid = (left_mark + right_mark) // 2
            if nums[mid] == search_val:
                return mid
            elif nums[mid] < search_val:
                left_mark = mid + 1
            else:
                right_mark = mid - 1
        return -1


if __name__ == '__main__':
    print(Solution().binarySearch([1, 3, 5, 6, 7, 10, 40], 7))
