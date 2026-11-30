class Person:
    def __init__(self, name):
        self.name = name


class Lamp:
    def __init__(self):
        self.on = False

    def switch(self):
        self.on = not self.on

    def is_on(self):
        return self.on


class Heater:
    def __init__(self, room):
        self.room = room


print(Person("Ada").name)        # Ada
lamp = Lamp()
lamp.switch()
print(lamp.on)                   # True
print(Heater("kitchen").room)    # kitchen
lamp = Lamp()
if lamp.is_on():
    print("The light is on")
else:
    print("The light is off")    # this one
