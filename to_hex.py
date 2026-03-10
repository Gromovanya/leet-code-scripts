import time


class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        my_hex = ""
        hex_dict = {
            0: "0", 1: "1", 2: "2",
            3: "3", 4: "4", 5: "5",
            6: "6", 7: "7", 8: "8",
            9: "9", 10: "a", 11: "b",
            12: "c", 13: "d", 14: "e",
            15: "f"
        }
        while num > 0:
            residue = num % 16
            my_hex = hex_dict[residue] + my_hex
            num //= 16
        return my_hex




if __name__ == '__main__':
    start_time = time.time()
    result = Solution().toHex(11234324)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
