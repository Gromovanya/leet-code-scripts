# Дано целое число x, вернуть, true если xэтопалиндром, и falseв противном случае.

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if str(x) == str(x)[::-1]:
            return True
        return False


if __name__ == '__main__':
    print(Solution().isPalindrome(10))