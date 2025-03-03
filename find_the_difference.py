import time


class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        for char in set(t):
            if char not in s:
                return char
            elif t.count(char) != s.count(char):
                return char

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findTheDifference("aa", "aaa")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
