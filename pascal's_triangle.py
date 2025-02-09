class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        pascals_triangle = [[1]] if numRows >= 1 else []
        pascals_triangle = [[1], [1, 1]] if numRows >= 2 else pascals_triangle
        for row in range(1, numRows - 1):
            temp_row = [1] + [pascals_triangle[row][num_index] + pascals_triangle[row][num_index - 1]
                                   for num_index in range(1, len(pascals_triangle[row]))] + [1]

            pascals_triangle.append(temp_row)

        return pascals_triangle

if __name__ == '__main__':
    print(Solution().generate(100))