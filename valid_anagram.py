class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
if __name__ == '__main__':
    result = Solution().isAnagram("anagram","nagaram")
    print(result)