class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        self.prefix_sum = [0] * (len(nums) + 1)

        # Вычисляем префиксные суммы
        for i in range(len(nums)):
            print(self.prefix_sum)
            self.prefix_sum[i + 1] = self.prefix_sum[i] + nums[i]

    def sumRange(self, left: int, right: int) -> int:
        if left <= right:
            # Используем префиксные суммы для быстрого вычисления
            return self.prefix_sum[right + 1] - self.prefix_sum[left]
        raise ValueError("the left side must be less than or equal to the right side!")


if __name__ == '__main__':
    num_array = NumArray([-2, 0, 3, -5, 2, -1])
    print(num_array.prefix_sum)
    print(num_array.sumRange(0, 2))
    print(num_array.sumRange(2, 5))
    print(num_array.sumRange(0, 5))
