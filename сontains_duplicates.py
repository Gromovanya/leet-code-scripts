import time

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return not len(nums) == len(set(nums))



if __name__ == '__main__':
    start_time = time.time()  # Начало замера времени
    result = Solution().containsDuplicate([1,2,3,1])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")  # Ограничиваем до 3 знаков после запятой