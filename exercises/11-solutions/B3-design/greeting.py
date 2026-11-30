def greeting(name):
    return "Hello, " + name + "!"

print(greeting("Ada"))



class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return "Hello, " + self.name + "!"


print(Greeter("Ada").greet())          # the same, with a class that is not needed
