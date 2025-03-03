import time

class Solution:
    def firstUniqChar(self, s: str) -> int:
        counter_ind = []
        for char in set(s):
            if s.count(char) == 1:
                counter_ind.append(s.index(char))

        return min(counter_ind) if counter_ind else -1
    
if __name__ == '__main__':
    start_time = time.time()
    result = Solution().firstUniqChar("aabb")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
