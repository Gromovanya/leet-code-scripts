import time


class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = list(set(nums))
        first_max = max(nums)
        if len(nums) <= 2:
            return first_max
        else:
            nums.remove(first_max)
            second_max = max(nums)
            nums.remove(second_max)
            third_max = max(nums)
        return third_max

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().thirdMax([1, 2])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
