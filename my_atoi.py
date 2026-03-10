import time


class Solution:
    def myAtoi(self, s: str) -> int:
        neg = ""
        s = s.lstrip()
        if not s:
            return 0

        if s[0] == "-":
            neg += "-"
            s = s[1:]

        elif s[0] == "+":
            neg += "+"
            s = s[1:]

        res = []
        for char in s:
            if not char.isdigit():
                break
            elif char != "0":
                res.append(char)
        res = int(neg + "".join(res)) if res else 0
        print(res)
        if res < -2**31:
            return -2**31
        elif res > 2**31 - 1:
            return 2**31 - 1
        return -2**31 if res < -2**31 or res > 2**31 - 1 else res

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().myAtoi("21474836460")
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
