class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:

        num_index2 = 0
        num_index1 = 0
        while nums1 and nums2 and num_index2 < n:
            if num_index1 >= m + num_index2 and nums1[num_index1] == 0:
                nums1[num_index1] = nums2[num_index2]
                num_index2 += 1
            elif nums1[num_index1] >= nums2[num_index2]:
                nums1.insert(num_index1, nums2[num_index2])
                num_index2 += 1
                nums1.pop()
            num_index1 += 1



        print(nums1)


if __name__ == '__main__':
    Solution().merge([1], 1, [0], 0)