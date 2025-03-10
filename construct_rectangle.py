import time
import math

class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        for i in range(int(math.sqrt(area)), 0, -1):
            if area % i == 0:
                l = area // i
                w = i
                return [l, w]

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().constructRectangle(4)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
