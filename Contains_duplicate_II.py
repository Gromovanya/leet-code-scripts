import time


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        duplicates = {}
        for index_num in range(len(nums)):
            if nums[index_num] not in duplicates.keys():
                duplicates[nums[index_num]] = [index_num]
            else:
                duplicates[nums[index_num]].append(index_num)
        for dup_value in duplicates.values():
            if len(dup_value) > 1:
                for num_index in range(len(dup_value) - 1):
                    if abs(dup_value[num_index] - dup_value[num_index + 1]) <= k:
                        return True
        return False


if __name__ == '__main__':
    start_time = time.time()  # Начало замера времени
    result = Solution().containsNearbyDuplicate([1, 2, 0, 1], 3)
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")  # Ограничиваем до 3 знаков после запятой
