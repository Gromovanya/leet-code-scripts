class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        sqrt = int(num ** 0.5)
        return sqrt * sqrt == num


if __name__ == '__main__':
    res = Solution().isPerfectSquare(16)
    print(res)