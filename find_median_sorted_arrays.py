import time
from operator import itemgetter


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2:list[int]) -> float:
        sorted_nums = sorted(nums1 + nums2)
        n = len(sorted_nums)
        return sorted_nums[n // 2] if n % 2 == 1 else (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findMedianSortedArrays([1, 2], [3, 4])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
