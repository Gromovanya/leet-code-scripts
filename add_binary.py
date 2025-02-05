class Solution(object):
    def addBinary(self, a, b):

        result = ""
        residue = 0
        
        max_str = max(a, b, key=len) if len(a) != len(b) else a  # max_str будет "1010"
        min_str = min(a, b, key=len).zfill(len(max_str)) if len(a) != len(b) else b


        for value in range(len(max_str) - 1, -1, -1):
            temp_res = bin((int(max_str[value]) + int(min_str[value]) + residue))
            residue = int(temp_res[2]) if len(temp_res) > 3 else 0
            result = temp_res[-1] + result
        if residue != 0:
            result = str(residue) + result

        return result

# 0
if __name__ == '__main__':
    print(Solution().addBinary("1", "111"))