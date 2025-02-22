class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        max_nums = max(nums1, nums2)
        min_nums = min(nums1, nums2)
        for i in max_nums:
            if i not in min_nums:
                max_nums.remove(i)
        return max_nums


if __name__ == '__main__':
    res = Solution().intersect([1,2,1,2,1,2], [2,2,2])
    print(res)
