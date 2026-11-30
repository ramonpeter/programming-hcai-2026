class Playlist:
    count = 0

    def __init__(self, name):
        self.name = name
        self.songs = []
        Playlist.count += 1

    def add(self, song):
        self.songs.append(song)



running = Playlist("Running")
sleep = Playlist("Sleep")
running.add("Track 1")
print(sleep.songs, running.songs, Playlist.count)     # [] ['Track 1'] 2
