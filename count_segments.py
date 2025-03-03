import time


class Solution:
    def countSegments(self, s: str) -> int:
        return len(s.split())


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().countSegments("Hello, my name is John")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
