# Условие задачи:
# Есть большая доска и на ней по координатам расположены: суслик, собака и норы
# Задача суслика добежать до ближайшей норы
# Задача собаки догнать суслика
# Собака бежит быстрее суслика
# Цель узнать сможет ли суслик добежать до норы и что-бы его не догнала собака
# Собака, суслик и норы расположены по координатам
# Выполнять используя классы

import math
import random

class Gopher:
    def __init__(self, speed: int, coord_gop: list=[]):
        self.coord_gop = coord_gop
        self.speed = speed


class Dog:
    def __init__(self, speed: int, coord_dog: list=[]):
        self.coord_dog = coord_dog
        self.speed = speed

class Burrow:
    def __init__(self, count_burrow: int, coord_burrows: list=[]):
        self.count_burrow = count_burrow
        self.coord_burrows = coord_burrows

class ManagerTask:
    def __init__(self, dog: Dog, gopher: Gopher, burrow: Burrow, size_fields: tuple):
        self.dog = dog
        self.gopher = gopher
        self.burrow = burrow
        self.size_fields = size_fields

    def create_coord_values(self):
        i = 0
        if not self.burrow.coord_burrows:
            while i < self.burrow.count_burrow:
                x = random.randint(0, self.size_fields[0])
                y = random.randint(0, self.size_fields[1])
                if [x, y] not in self.burrow.coord_burrows:
                    self.burrow.coord_burrows.append([x, y])
                    i += 1
        if not self.gopher.coord_gop:
            x = random.randint(0, self.size_fields[0])
            y = random.randint(0, self.size_fields[1])
            self.gopher.coord_gop = [x, y]
        if not self.dog.coord_dog:
            x = random.randint(0, self.size_fields[0])
            y = random.randint(0, self.size_fields[1])
            self.dog.coord_dog = [x, y]


    def nearby_burrow(self):
        nearest_burrow = None
        min_distance = math.inf
        for coordinates in self.burrow.coord_burrows:
            distance = math.sqrt((self.gopher.coord_gop[0] - coordinates[0]) ** 2 +
                                 (self.gopher.coord_gop[1] - coordinates[1]) ** 2)
            if distance < min_distance:
                min_distance = distance
                nearest_burrow = coordinates
        return nearest_burrow

    def target(self, coord_animal: list, coord_target_x: int, coord_target_y: int, speed: int):
        for _ in range(speed):
            if coord_animal[0] != coord_target_x:
                coord_animal[0] += 1 if coord_animal[0] < coord_target_x else -1
            if coord_animal[1] != coord_target_y:
                coord_animal[1] += 1 if coord_animal[1] < coord_target_y else -1

    def manager(self):
        nearby_bur = self.nearby_burrow()
        print(f"Координаты: \n"
              f"Суслик - {self.gopher.coord_gop}\n"
              f"Собака - {self.dog.coord_dog}\n"
              f"Ближайшая нора - {nearby_bur}\n")
        x_bur = nearby_bur[0]
        y_bur = nearby_bur[1]

        while self.gopher.coord_gop != nearby_bur:
            self.target(self.gopher.coord_gop, x_bur, y_bur, self.gopher.speed)
            self.target(self.dog.coord_dog, self.gopher.coord_gop[0], self.gopher.coord_gop[1], self.dog.speed)
            print(f"Суслик находится - {self.gopher.coord_gop}")
            print(f"Cобака находится - {self.dog.coord_dog}\n")

            if self.dog.coord_dog == self.gopher.coord_gop:
                return "Собака поймала суслика!"

        return "Суслик успел добежать до норы быстрее собаки!"


if __name__ == '__main__':
    out_dog = Dog(6)
    out_gopher = Gopher(4)
    out_burrow = Burrow(10)
    manager_task = ManagerTask(out_dog, out_gopher, out_burrow, (500, 500))
    manager_task.create_coord_values()
    print(manager_task.manager())
