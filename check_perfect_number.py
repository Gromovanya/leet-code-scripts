import time

class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False

        sum_div = 0

        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                sum_div += i
                if i != 1 and i != num // i:
                    sum_div += num // i

        return sum_div == num

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().checkPerfectNumber(28)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
