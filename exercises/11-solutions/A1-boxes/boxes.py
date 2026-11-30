class Box:
    def __init__(self, x):
        self.x = x

    def double(self):
        self.x = 2 * self.x

    def doubled(self):
        return Box(2 * self.x)


# (1)
a = Box(3)
b = Box(3)
a.double()
print(a.x, b.x)          # 6 3

# (2)
a = Box(3)
b = a
b.double()
print(a.x, b.x)          # 6 6

# (3)
a = Box(3)
b = a.doubled()
c = a.double()
print(a.x, b.x, c)       # 6 6 None

# (4)
def reset(box):
    box.x = 0

def replace(box):
    box = Box(99)

a = Box(3)
b = Box(3)
reset(a)
replace(b)
print(a.x, b.x)          # 0 3
