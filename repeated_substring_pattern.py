import time


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        first_pat = s[0]
        list_pat = []
        temp_pat = s[0]
        for i in range(1, len(s)):
            if s[i] == first_pat:
                list_pat.append(temp_pat)
                temp_pat = s[i]
            else:
                temp_pat += s[i]
        if list_pat and temp_pat != list_pat[-1]:
            list_pat.append(temp_pat)
        print(list_pat)
        return len(set(list_pat)) == 1

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().repeatedSubstringPattern("abaababaab")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
