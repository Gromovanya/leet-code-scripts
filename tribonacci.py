class Solution:
    def my_tribonacci(self, trib):
        if trib <= 2:
            return 0
        elif trib == 3:
            return 1
        first = 0
        second = 0
        third = 1
        for _ in range(2, trib):
            first, second, third = second, third, first + second + third
        return third



if __name__ == '__main__':
    print(Solution().my_tribonacci(8))


