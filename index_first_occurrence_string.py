class Solution(object):
    def strStr(self, haystack, needle):
        first_char_index = haystack.find(needle)
        return first_char_index



if __name__ == '__main__':
    print(Solution().strStr("sadbutsad", "sad"))