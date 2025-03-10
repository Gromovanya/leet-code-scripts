import time


class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_successive = 0
        cur_successive = 0


        for num in nums:
            if num == 1:
                cur_successive += 1
                if max_successive < cur_successive:
                    max_successive = cur_successive
            else:
                cur_successive = 0

        return max_successive


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findMaxConsecutiveOnes([1,0,1,1,0,1])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
