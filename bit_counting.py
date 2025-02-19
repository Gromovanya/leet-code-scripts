# при 2
# 0,1,1

# при 5 - 0, 1, 2, 3, 4, 5
# 0, 1, 1, 2, 1, 2

class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans





if __name__ == '__main__':
    result = Solution().countBits(5)
    print(f"Результат: {result}")
