class Solution:
    def adjacent_substrings(self, s: str, n: int) -> bool:
        temp_str = 0
        for char1 in range(len(s)):
            for char2 in range(char1 + 1, len(s)):
                print(s[char2], s[char1])
            print()
        return False


if __name__ == '__main__':
    result = Solution().adjacent_substrings("1296", 36)
    print(result)
