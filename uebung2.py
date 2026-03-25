import math

class Vector3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"

    def __add__(self, other):
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        if type(other) == Vector3:
            return Vector3(self.x * other.x, self.y * other.y, self.z * other.z)
        if type(other) == float or type(other) == int:
            return Vector3(self.x * other, self.y * other, self.z * other)

    def __rmul__(self, other):
        return self.__mul__(other)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        cx = self.y * other.z - self.z * other.y
        cy = self.z * other.x - self.x * other.z
        cz = self.x * other.y - self.y * other.x
        return Vector3(cx, cy, cz)

    def normalize(self):
        laenge = math.sqrt(self.x**2 + self.y**2 + self.z**2)
        self.x = self.x / laenge
        self.y = self.y / laenge
        self.z = self.z / laenge


# ein paar Tests
a = Vector3(3, 4, 2)
b = Vector3(2, 1, 0)

print("a:", a)
print("b:", b)
print("a + b:", a + b)
print("a - b:", a - b)

c = a * b
print("a * b (komponentenweise):", c)

print("a dot b:", a.dot(b))
print("a cross b:", a.cross(b))

d = 3 * a
print("3 * a:", d)

e = a * 2.5
print("a * 2.5:", e)

a.normalize()
print("a normalisiert:", a)