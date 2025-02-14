import time

class Solution:
    def maximumSum(self, nums: list[int]) -> int:
        res = 0
        digits_and_numbers = []
        for num in nums:
            temp_res = 0
            for str_num in str(num):
                temp_res += int(str_num)
            digits_and_numbers.append((temp_res, num))
        digits_and_numbers = sorted(digits_and_numbers)
        for tuple_ind in range(len(digits_and_numbers) - 1):
            if (digits_and_numbers[tuple_ind][0] == digits_and_numbers[tuple_ind + 1][0] and
                res < digits_and_numbers[tuple_ind][1] + digits_and_numbers[tuple_ind + 1][1]):
                res = digits_and_numbers[tuple_ind][1] + digits_and_numbers[tuple_ind + 1][1]

        return res if res else -1

if __name__ == '__main__':
    start_time = time.time() # Начало замера времени
    result = Solution().maximumSum([806283322,670165995,843028088,19543690,381044537,339188397,596064392,309315193,232146240,860537512,65084154,777907795,239823014,718744632,31541588,948796806,177156603,727202758,218509384,333021186,740909441,286881326,96671284,423546460,334473330,437677630,129099965,239871033,264448379,36919198,747392708,981363736,474774242,476443026,246583568,723661977,979480240,418651847,200426470,740496627,489790159,928500199,56284151,137312775,84068716,949194868,927542413,317240947,278128037,148703901,503352728,949332175,280207919,35605562,34690208,439618098,241634093,28637804])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")  # Ограничиваем до 3 знаков после запятой