class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def sum(self, p):
        return Point(self.x + p.x, self.y + p.y)

    def print_point(self):
        print(f"(x: {self.x}, y: {self.y})")

    def __add__(self, p):
        return self.sum(p)

p1 = Point(3, 2)
p2 = Point(6, 3)

p3 = p1.sum(p2)
p3.print_point()

p4 = p1 + p2 + p3
p4.print_point()