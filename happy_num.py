class Solution:
    def isHappy(self, n: int) -> bool:
        exit_res = []
        while n != 1:
            temp_res = 0
            for num in str(n):
                temp_res += (int(num)**2)
            n = temp_res
            exit_res.append(temp_res)
            if exit_res.count(temp_res) > 1:
                return False
        return True


if __name__ == '__main__':
    print(Solution().isHappy(19))