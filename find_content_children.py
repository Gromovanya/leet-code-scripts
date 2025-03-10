import time


class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        res = 0
        g = sorted(g)
        s = sorted(s)
        greed, cookie = 0, 0
        while greed < len(g) and cookie < len(s):
            if s[cookie] >= g[greed]:
                res += 1
                greed += 1
            cookie += 1
        return res


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findContentChildren([2,2], [1,2,1])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
