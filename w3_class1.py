class Playlist:
  def __init__(self, name):
    self.name = name
    self.songs = []
    
  def addsongs(self, song):
    self.songs.append(song)
    print(f"Added song: {song}")
        
  def removesongs(self, song):
    if song in self.songs:
      self.songs.remove(song)
      print(f"Removed song: {song}")
   
  def showsongs(self):
    print(f"All songs in playlist {self.name} are: {self.songs}")
     
     
p1 = Playlist("My Favorites")
p1.addsongs("Kalusukovalani")
p1.addsongs("Nuvve Nuvve")
p1.addsongs("Hello Brother")

p1.showsongs()

p1.removesongs("Nuvve Nuvve")
p1.showsongs()

p1.addsongs("Jayam")
p1.showsongs()
        