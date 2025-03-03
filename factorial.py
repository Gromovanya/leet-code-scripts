class Solution:
    def search_factorial_num(self, fact: int) -> int:
        fact_num = 1
        for cur_fact in range(1, fact + 1):
            fact_num = fact_num * cur_fact
        return fact_num


if __name__ == '__main__':
    res = Solution().search_factorial_num(3)
    print(res)