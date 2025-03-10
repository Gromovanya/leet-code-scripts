import time


class Solution:
    def findComplement(self, num: int) -> int:
        inverted_string = "".join("1" if char == "0" else "0" for char in bin(num)[2:])
        return int(inverted_string, 2)

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findComplement(1)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
