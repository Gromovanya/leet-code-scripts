import time
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums = sorted(nums)
        num = 0
        while num < len(nums) - 1:
            if nums[num] != num:
                return num
            elif num + 1 != nums[num + 1]:
                return num + 1
            num += 1
        return num if nums[-1] != num else nums[-1] + 1

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().missingNumber([1])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")