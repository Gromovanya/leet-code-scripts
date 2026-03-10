import time


class Solution:
    LED_MAX = 10

    def readBinaryWatch(self, turnedOn: int) -> list[str]:
        leds = {
            "hour": [1, 2, 4, 8],
            "min": [1, 2, 4, 8, 16, 32]
        }
        leds_on = []
        cur_hour = 0


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().readBinaryWatch(2)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
