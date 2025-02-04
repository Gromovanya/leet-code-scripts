class Solution(object):
    def plusOne(self, digits):
        # str_digits = str(digits)[1:-1].replace(' ', '').replace(',', '')
        # str_digits = str(int(str_digits) + 1)
        # new_digits = []
        #
        # for digit in str_digits:
        #     new_digits.append(int(digit))
        #
        # return new_digits

        right = len(digits) - 1
        digits[-1] += 1

        while right >= 0:
            if len(str(digits[right])) > 1:
                digits[right] = 0
                if right == 0:
                    digits[right] = 1
                    digits.append(0)
                else:
                    digits[right - 1] += 1
            else:
                return digits
            right -= 1
        return digits


if __name__ == '__main__':
    print(Solution().plusOne([9, 9, 9]))