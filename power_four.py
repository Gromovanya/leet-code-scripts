class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n < 1:
            return False

        while n % 4 == 0:
            n //= 4

        return n == 1



if __name__ == '__main__':
    res = Solution().isPowerOfFour(4)
    print(res)