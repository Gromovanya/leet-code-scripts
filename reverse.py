import time


class Solution:
    def reverse(self, x: int) -> int:
        # 1 Вариант
        # res = int(str(x)[::-1]) if x >= 0 else int("-" + str(x)[:0:-1])
        # return 0 if res < -2**31 or res > 2**31 - 1 else res

        # 2 Вариант
        sign = -1 if x < 0 else 1
        x *= sign
        res = 0

        while x:
            res = res * 10 + x % 10
            x //= 10

        res *= sign

        if res < -2**31 or res > 2**31 - 1:
            return 0
        return res


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().reverse(15342364)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
