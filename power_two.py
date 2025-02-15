import time


class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        degree = 1
        while True:
            if degree == n:
                return True
            elif degree > n:
                return False
            degree *= 2






if __name__ == '__main__':
    start_time = time.time()  # Начало замера времени
    result = Solution().isPowerOfTwo(1)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")