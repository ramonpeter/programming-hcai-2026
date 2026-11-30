"""Part c: self.count += 1 instead of Playlist.count += 1."""


class Playlist:
    count = 0

    def __init__(self, name):
        self.name = name
        self.count += 1


running = Playlist("Running")
sleep = Playlist("Sleep")
print(Playlist.count, running.count, sleep.count)     # 0 1 1
