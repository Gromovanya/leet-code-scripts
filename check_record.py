import time


class Solution:
    def checkRecord(self, s: str) -> bool:
        if s.count("A") >= 2:
            return False
        late = 0
        for char in s:
            if char == "L":
                late += 1
            else:
                late = 0

            if late >= 3:
                return False
        return True

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().checkRecord("PPALLL")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
