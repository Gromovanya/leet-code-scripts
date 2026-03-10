import time


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2:list[int]) -> list[int]:
        # 1 Вариант
        # right_max_el = []
        #
        # for num1 in nums1:
        #     cur_ind = nums2.index(num1)
        #     for num2 in nums2[cur_ind + 1:]:
        #         if num2 > num1:
        #             right_max_el.append(num2)
        #             break
        #     else:
        #         right_max_el.append(-1)
        # return right_max_el


        # 2 Вариант
        next_greater = {}
        stack = []

        for num in nums2:
            while stack and stack[-1] < num:
                next_greater[stack.pop()] = num
            stack.append(num)
        return [next_greater.get(num, -1) for num in nums1]

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().nextGreaterElement([2,4], [1,2,3,4])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
