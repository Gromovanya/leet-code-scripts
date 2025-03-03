class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        list_magazine = list(magazine)
        for value in ransomNote:
            if value in list_magazine:
                list_magazine.remove(value)
            else:
                return False
        return True


if __name__ == '__main__':
    res = Solution().canConstruct("aa", "ab")
    print(res)