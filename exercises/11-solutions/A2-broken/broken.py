"""The four classes from the sheet, as given. Each one is run inside try, so the program goes on."""


class Person:
    def __init__(self, name):
        name = name


class Lamp:
    def __init__(self):
        self.on = False

    def switch(self):
        self.on = not self.on

    def is_on(self):
        return self.on


class Heater:
    def __int__(self, room):
        self.room = room


try:
    print(Person("Ada").name)
except AttributeError as e:
    print("(1) AttributeError:", e)

try:
    lamp = Lamp
    lamp.switch()
except TypeError as e:
    print("(2) TypeError:", e)

try:
    h = Heater("kitchen")
except TypeError as e:
    print("(3) TypeError:", e)

lamp = Lamp()
if lamp.is_on:
    print("(4) The light is on, says the program")
print("(4) lamp.is_on is", lamp.is_on)
print("(4) lamp.is_on() is", lamp.is_on())
