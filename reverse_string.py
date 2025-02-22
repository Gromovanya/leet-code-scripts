class Solution:
    def reverseString(self, s: list[str]) -> None:
        s[:] = s[::-1]


if __name__ == '__main__':
    res = Solution().reverseString(["h","e","l","l","o"])
    print(res)