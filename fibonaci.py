class Solution:
    def my_fibonaci(self, fib):
        if fib <= 1:
            return fib
        first = 0
        second = 1
        for _ in range(1, fib):
            first, second = second, first + second
        return second


if __name__ == '__main__':
    print(Solution().my_fibonaci(7))


