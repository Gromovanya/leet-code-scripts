import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = re.sub(r"[^a-zA-Z\d]+", "", s).lower()
        return s == s[::-1]


if __name__ == '__main__':
    print(Solution().isPalindrome("0P"))