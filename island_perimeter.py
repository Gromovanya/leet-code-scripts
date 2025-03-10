import time


class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        facets = 0
        rows, cols = len(grid), len(grid[0])

        # 1 Вариант
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]:
                    if j == 0 or not grid[i][j - 1]:
                        facets += 1
                    if j == len(grid[i]) - 1 or not grid[i][j + 1]:
                        facets += 1
                    if i == 0 or not grid[i - 1][j]:
                        facets += 1
                    if i == len(grid) - 1 or not grid[i + 1][j]:
                        facets += 1

        # 2 Вариант более быстрый
        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == 1:
        #             facets += 4
        #             if i > 0 and grid[i - 1][j] == 1:
        #                 facets -= 2
        #             if j > 0 and grid[i][j - 1] == 1:
        #                 facets -= 2
        return facets


if __name__ == '__main__':
    start_time = time.time()
    result = Solution().islandPerimeter([[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
