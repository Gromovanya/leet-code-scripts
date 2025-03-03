import time


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        char_t, len_t = 0, len(t)
        char_s, len_s = 0, len(s)
        while char_t < len_t and char_s < len_s:
            if s[char_s] == t[char_t]:
                char_s += 1
            char_t += 1
        return char_s == len_s

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().isSubsequence("b", "abc")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
