import time


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        res_num = []
        residue = 0

        max_len = max(len(num1), len(num2))
        num1 = num1.zfill(max_len)
        num2 = num2.zfill(max_len)

        for char in range(len(num1) - 1, -1, -1):
            sum_temp_num = int(num1[char]) + int(num2[char]) + residue
            residue = sum_temp_num // 10
            res_num.append(str(sum_temp_num % 10))

        if residue:
            res_num.append(str(residue))

        return ''.join(res_num[::-1])


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().addStrings("999", "999")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
