import time


class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        count_substr = 0
        n = len(s)
        for start in range(n):
            for end in range(start + 1, n + 1):
                substr = s[start:end]
                if  "a" in substr and "b" in substr and "c" in substr:
                    count_substr += 1

        return count_substr

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().numberOfSubstrings("aaacb")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
