import time
from collections import Counter


class Solution:
    def longestPalindrome(self, s: str) -> int:
        len_palindrome = 0
        count_dict = Counter(s)

        for count_char in count_dict:
            if count_dict[count_char] % 2 != 0:
                len_palindrome += count_dict[count_char] - 1
                if len_palindrome % 2 == 0:
                    len_palindrome += 1
            elif count_dict[count_char] % 2 == 0:
                len_palindrome += count_dict[count_char]
        print(count_dict)
        return len_palindrome


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().longestPalindrome("bnanas")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
