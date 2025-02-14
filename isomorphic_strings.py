class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        res_dict = {}
        if len(set(s)) != len(set(t)):
            return False
        for str_index in range(len(s)):
            if s[str_index] not in res_dict.keys() and t[str_index] not in res_dict.values():
                res_dict[s[str_index]] = t[str_index]
            if t[str_index] != res_dict.get(s[str_index], 0):
                return False
        return True

if __name__ == '__main__':
    print(Solution().isIsomorphic("badc", "baba"))