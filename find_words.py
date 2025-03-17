import time


class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        true_string = []
        possible_option = None
        for word in words:
            if word[0].lower() in "qwertyuiop":
                possible_option = "qwertyuiop"
            elif word[0].lower() in "asdfghjkl":
                possible_option = "asdfghjkl"
            elif word[0].lower() in "zxcvbnm":
                possible_option = "zxcvbnm"
            for char in word:
                if char.lower() not in possible_option:
                    break
            else:
                true_string.append(word)

        return true_string

if __name__ == '__main__':
    start_time = time.time()
    result = Solution().findWords(["Hello","Alaska","Dad","Peace"])
    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {result}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
