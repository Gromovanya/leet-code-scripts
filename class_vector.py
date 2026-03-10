class Vector:
    def __init__(self, vector_coord: list[int]):
        self.vector_coord = vector_coord

    def __add__(self, other):
        if len(other.vector_coord) != len(self.vector_coord):
            raise ValueError("Length vector1 not equal vector2")
        return Vector([self.vector_coord[vect] + other.vector_coord[vect] for vect in range(len(self.vector_coord))])

    def __sub__(self, other):
        if len(other.vector_coord) != len(self.vector_coord):
            raise ValueError("Length vector1 not equal vector2")
        return Vector([self.vector_coord[vect] - other.vector_coord[vect] for vect in range(len(self.vector_coord))])

    def mul_vector(self, scalar):
        return Vector([vect * scalar for vect in self.vector_coord])

    def magnitude(self):
        return (sum(vect ** 2 for vect in self.vector_coord)) ** 0.5

    def dot(self, other):
        if len(other.vector_coord) != len(self.vector_coord):
            raise ValueError("Length vector1 not equal vector2")
        return sum(self.vector_coord[vect] * other.vector_coord[vect] for vect in range(len(self.vector_coord)))



if __name__ == '__main__':
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, 5, 6])

    v3 = v1 + v2
    v4 = v1 - v2
    v5 = v1.mul_vector(2)
    dot_product = v1.dot(v2)
    magnitude_v1 = v1.magnitude()

    print(v1.vector_coord)
    print(v2.vector_coord)
    print(v3.vector_coord)
    print(v4.vector_coord)
    print(v5.vector_coord)
    print(magnitude_v1)
    print(dot_product)
