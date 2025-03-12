import time


class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        return len(max(a, b, key=len)) if a != b else -1

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findLUSlength("aefawfawfawfaw", "aefawfeawfwafwaef")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
