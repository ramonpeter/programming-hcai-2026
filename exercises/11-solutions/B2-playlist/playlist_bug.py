class Playlist:
    songs = []
    count = 0

    def __init__(self, name):
        self.name = name
        Playlist.count += 1

    def add(self, song):
        self.songs.append(song)

running = Playlist("Running")
sleep = Playlist("Sleep")
running.add("Track 1")
print(sleep.songs, Playlist.count)     # ['Track 1'] 2
