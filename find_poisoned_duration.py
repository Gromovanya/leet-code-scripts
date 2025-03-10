import time


class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total_duration = 0

        if not timeSeries:
            return total_duration

        for i in range(1, len(timeSeries)):
            time_diff = timeSeries[i] - timeSeries[i - 1]
            if time_diff < duration:
                total_duration += time_diff
            else:
                total_duration += duration

        total_duration += duration
        return total_duration

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findPoisonedDuration([1, 2], 2)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
