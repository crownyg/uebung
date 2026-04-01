import math


class Punkt:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Figur:
    def __init__(self):
        self.name = "Figur"

    def Umfang(self):
        return 0

    def __str__(self):
        return self.name


class Kreis(Figur):
    def __init__(self, mittelpunkt, radius):
        super().__init__()
        self.name = "Kreis"
        self.mittelpunkt = mittelpunkt
        self.radius = radius

    def Umfang(self):
        return 2 * math.pi * self.radius

    def __str__(self):
        return f"Kreis M=({self.mittelpunkt.x},{self.mittelpunkt.y}) r={self.radius}"


class Rechteck(Figur):
    def __init__(self, p1, p2):
        super().__init__()
        self.name = "Rechteck"
        self.p1 = p1
        self.p2 = p2

    def Umfang(self):
        breite = abs(self.p2.x - self.p1.x)
        hoehe = abs(self.p2.y - self.p1.y)
        return 2 * (breite + hoehe)

    def __str__(self):
        return f"Rechteck ({self.p1.x},{self.p1.y}) - ({self.p2.x},{self.p2.y})"


class Dreieck(Figur):
    def __init__(self, p1, p2, p3):
        super().__init__()
        self.name = "Dreieck"
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def seite(self, a, b):
        return math.sqrt((b.x - a.x)**2 + (b.y - a.y)**2)

    def Umfang(self):
        return self.seite(self.p1, self.p2) + self.seite(self.p2, self.p3) + self.seite(self.p3, self.p1)

    def __str__(self):
        return f"Dreieck ({self.p1.x},{self.p1.y}) ({self.p2.x},{self.p2.y}) ({self.p3.x},{self.p3.y})"


class Polygon(Figur):
    def __init__(self, *punkte):
        super().__init__()
        self.name = "Polygon"
        self.punkte = punkte

    def seite(self, a, b):
        return math.sqrt((b.x - a.x)**2 + (b.y - a.y)**2)

    def Umfang(self):
        total = 0
        for i in range(len(self.punkte)):
            a = self.punkte[i]
            b = self.punkte[(i + 1) % len(self.punkte)]
            total += self.seite(a, b)
        return total

    def __str__(self):
        coords = " ".join([f"({p.x},{p.y})" for p in self.punkte])
        return f"Polygon {coords}"


# test
k = Kreis(Punkt(2.3, 4.2), 3.4)
print(k)
print("Umfang:", round(k.Umfang(), 2))

r = Rechteck(Punkt(0, 0), Punkt(10, 15))
print(r)
print("Umfang:", r.Umfang())

d = Dreieck(Punkt(0, 0), Punkt(4, 0), Punkt(0, 3))
print(d)
print("Umfang:", round(d.Umfang(), 2))

p = Polygon(Punkt(0, 0), Punkt(4, 0), Punkt(4, 3), Punkt(0, 3))
print(p)
print("Umfang:", round(p.Umfang(), 2))
