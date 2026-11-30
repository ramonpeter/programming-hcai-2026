class Clock:
    """A 24-hour clock with hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def show(self):
        """Return the time as a string like "09:05"."""
        return f"{self.hours:02d}:{self.minutes:02d}"

    def tick(self):
        """Move the clock on by one minute."""
        self.minutes += 1
        if self.minutes == 60:
            self.minutes = 0
            self.hours += 1
            if self.hours == 24:
                self.hours = 0

    def add(self, minutes):
        """Move the clock on by minutes, which may be any whole number."""
        total = (self.hours * 60 + self.minutes + minutes) % (24 * 60)
        self.hours = total // 60
        self.minutes = total % 60



if __name__ == "__main__":
    c = Clock(23, 58)
    c.tick()
    c.tick()
    c.tick()
    print(c.show())          # 00:01

    d = Clock(22, 30)
    d.add(150)
    print(d.show())          # 01:00

    d = Clock(0, 10)
    d.add(-20)
    print(d.show())          # 23:50
