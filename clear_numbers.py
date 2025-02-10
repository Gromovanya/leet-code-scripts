class Solution:
    def clearDigits(self, s: str) -> str:
        str_index = 0
        while str_index < len(s) - 1:
            if not s[str_index].isdigit() and s[str_index + 1].isdigit():
                s = s[:str_index] + s[str_index + 2:]
                str_index -= 1
            elif str_index > 0 and not s[str_index - 1].isdigit() and s[str_index].isdigit():
                str_index -= 1
                s = s[:str_index] + s[str_index + 2:]
            else:
                str_index += 1

        return s

if __name__ == '__main__':
    print(Solution().clearDigits("c3b44"))