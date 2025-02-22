class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        list_s = list(s)
        left, right = 0, len(list_s) - 1
        while left < right:
            while left < right and list_s[left] not in vowels:
                left += 1
            while left < right and list_s[right] not in vowels:
                right -= 1
            list_s[left], list_s[right] = list_s[right], list_s[left]
            left += 1
            right -= 1
        return "".join(list_s)


if __name__ == '__main__':
    res = Solution().reverseVowels("IceCreAm")
    print(res)
