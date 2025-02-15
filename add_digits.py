class Solution:
    def addDigits(self, num: int) -> int:
        temp_sum = 0
        ind_num = 0
        while len(str(num)) != 1:
            temp_sum += int(str(num)[ind_num])

            if ind_num == len(str(num)) - 1:
                ind_num = 0
                num = temp_sum
                temp_sum = 0
                continue

            ind_num += 1

        return num


if __name__ == '__main__':
    result = Solution().addDigits(0)
    print(result)