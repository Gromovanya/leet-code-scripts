class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s = s.split()
        follow_pattern = {}
        if len(s) != len(pattern):
            return False
        for char in range(len(s)):
            if pattern[char] not in follow_pattern.keys() and s[char] not in follow_pattern.values():
                follow_pattern[pattern[char]] = s[char]
            else:
                if s[char] != follow_pattern.get(pattern[char]):
                    return False
        return True


if __name__ == '__main__':
    result = Solution().wordPattern("abba", "dog dog dog dog")
    print(result)
