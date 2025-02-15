import time


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        index_map = {}
        for index_num, num in enumerate(nums):
            if num in index_map.keys():
                if index_num - index_map[num] <= k:
                    return True
            index_map[num] = index_num

        return False


if __name__ == '__main__':
    start_time = time.time()  # Начало замера времени
    result = Solution().containsNearbyDuplicate([1, 2, 0, 1], 3)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")  # Ограничиваем до 3 знаков после запятой
