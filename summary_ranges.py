import time

class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = []
        if nums:
            range_first = nums[0]
            for num in range(len(nums) - 1):
                if nums[num] + 1 != nums[num + 1]:
                    current_range = f"{range_first}" if range_first == nums[num] else f"{range_first}->{nums[num]}"
                    range_first = nums[num + 1]
                    ranges.append(current_range)
            current_range = f"{range_first}" if range_first == nums[-1] else f"{range_first}->{nums[-1]}"
            ranges.append(current_range)
        return ranges






if __name__ == '__main__':
    start_time = time.time()  # Начало замера времени
    result = Solution().summaryRanges([0,2,3,4,6,8])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")