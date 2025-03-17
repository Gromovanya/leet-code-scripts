import time


class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        pos, neg = 0, 0
        for num in nums:
            if num > 0:
                pos += 1
            elif num < 0:
                neg += 1
        return pos if pos >= neg else neg

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().maximumCount([-2,-1,-1,1,2,3])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
