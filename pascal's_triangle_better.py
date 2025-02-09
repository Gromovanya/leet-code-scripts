class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        pascals_triangle = [1] if rowIndex >= 0 else []
        pascals_triangle = [1, 1] if rowIndex >= 1 else pascals_triangle

        for _ in range(1, rowIndex):
            temp_row = pascals_triangle.copy()
            pascals_triangle = [1]

            for num_index in range(len(temp_row) - 1):
                pascals_triangle.append(temp_row[num_index] + temp_row[num_index + 1])
            pascals_triangle.append(1)
        return pascals_triangle



if __name__ == '__main__':
    print(Solution().getRow(3))