import time


class Solution:
    def convertToBase7(self, num: int) -> str:
        res, neg = "", ""
        if not num:
            return "0"

        elif num < 0:
            neg += "-"
            num = abs(num)

        while num > 0:
            residue = str(num % 7)
            num //= 7
            res += residue

        return neg + res[::-1]

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().convertToBase7(0)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
