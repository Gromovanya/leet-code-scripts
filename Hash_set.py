import time
import hashlib


class HashSet:

    def __init__(self):
        self.__bucket_count = 5
        self.__count_elem = 0
        self.iteration = [[] for _ in range(self.__bucket_count)]

    def get_hash_code(self, value):
        return int(hashlib.sha256(value.encode()).hexdigest(), 16) % self.__bucket_count

    def add(self, value):

        if not self.contains(value):
            if self.__count_elem == self.__bucket_count:
                self.__bucket_count *= 2
                new_iteration = [[] for _ in range(self.__bucket_count)]

                for bucket in self.iteration:
                    for item in bucket:
                        hash_code = self.get_hash_code(item)
                        new_iteration[hash_code].append(item)

                self.iteration = new_iteration

            hash_code = self.get_hash_code(value)
            self.iteration[hash_code].append(value)
            self.__count_elem += 1

    def contains(self, value):
        hash_code = self.get_hash_code(value)
        current_baquette = hash_code % self.__bucket_count

        for cur in self.iteration[current_baquette]:
            if cur == value:
                return True
        return False

    def remove(self, value):
        hash_code = self.get_hash_code(value)
        current_baquette = hash_code % self.__bucket_count

        try:
            self.iteration[current_baquette].remove(value)
            self.__count_elem -= 1
        except ValueError:
            pass


if __name__ == '__main__':
    start_time = time.time()

    hash_set = HashSet()
    hash_set.add("Миша")
    hash_set.add("Алёша")
    hash_set.add("Толя")

    # Проверка на наличие элемента
    print(hash_set.contains("Катя"))  # Вывод: False

    # Удаление элемента
    hash_set.remove("Толя")

    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {hash_set.iteration}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
