class Solution:
    def climbStairs(self, n: int) -> int:

        if n <= 1:
            return n

        first = 0
        second = 1
        for i in range(n):
            first, second = second, first + second
        return second

if __name__ == '__main__':
    print(Solution().climbStairs(8))
