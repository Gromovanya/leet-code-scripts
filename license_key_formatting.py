import time

# 1 Вариант!
# class Solution:
#     def licenseKeyFormatting(self, s: str, k: int) -> str:
#         new_string = []
#         intermediate_key = ""
#         new_s = s.replace('-', "").upper()
#
#         if not new_s:
#             return ""
#
#         for char in range(len(new_s) - 1, -1, -1):
#
#             intermediate_key += new_s[char]
#             if len(intermediate_key) == k:
#                 new_string.append(intermediate_key)
#                 intermediate_key = ""
#
#         if intermediate_key:
#             new_string.append(intermediate_key)
#         return "-".join(new_string)[::-1]

# 2 Вариант!
class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        new_s = s.replace('-', "").upper()

        if not new_s:
            return ""

        parts = []
        for i in range(len(new_s), 0, -k):
            parts.append(new_s[max(0, i - k):i])

        return '-'.join(reversed(parts))


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().licenseKeyFormatting("2-5g-3-J", 2)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
