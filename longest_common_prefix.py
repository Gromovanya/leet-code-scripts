class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        result = ""

        if not strs:
            return result

        for index_first_str in range(len(strs[0])):
            temp_res_str = strs[0][index_first_str]
            for index_string in range(1, len(strs)):
                if index_first_str >= len(strs[index_string]) or strs[index_string][index_first_str] != temp_res_str:
                    return result
            result += temp_res_str
        return result



if __name__ == '__main__':
    print(Solution().longestCommonPrefix(["a"]))