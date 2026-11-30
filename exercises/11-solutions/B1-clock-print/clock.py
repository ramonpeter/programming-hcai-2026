class Clock:
    """A 24-hour clock with hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def show(self):
        """Return the time as a string like "09:05"."""
        return f"{self.hours:02d}:{self.minutes:02d}"

    # def tick(self):
    #     """Move the clock on by one minute."""
    #     self.minutes += 1
    #     if self.minutes == 60:
    #         self.minutes = 0
    #         self.hours += 1
    #         if self.hours == 24:
    #             self.hours = 0

    # def add(self, minutes):
    #     """Move the clock on by minutes, which may be any whole number."""
    #     total = (self.hours * 60 + self.minutes + minutes) % (24 * 60)
    #     self.hours = total // 60
    #     self.minutes = total % 60


    def __str__(self):
        return self.show()

    def __repr__(self):
        return f"Clock({self.hours}, {self.minutes})"



if __name__ == "__main__":
    c = Clock(9, 5)
    print(c)                           # 09:05
    print([c, Clock(12, 0)])           # [Clock(9, 5), Clock(12, 0)]
    print(f"It is {c}")                # It is 09:05
    print(str(c) == c.show())          # True
    print(Clock(9, 5) == Clock(9, 5))  # False, two different objects
    print(c == c)                      # True
    print([1, 2] == [1, 2])            # True, lists compare their contents
