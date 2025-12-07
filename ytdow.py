from pytubefix import YouTube
from sys import argv
import os

#link = input("Video Link: ")

try:
    link = input("Video Link: ")
    print(" ")
    yt = YouTube(link)
    
    print("Tit ", yt.title)
    
    res = yt.streams.get_highest_resolution()    
    pop = os.chdir(r"C:\Users\eocha\downloads")
    res.download()
except OSError:
    #link = input("Video Link: ")
    #print(" ")
    yt = YouTube(link)
    
    #print("Tit ", yt.title)
    
    res = yt.streams.get_highest_resolution()    
    os.chdir(input("""
    Error Enter Directory: """))
    res.download()


    

print(" ")
print("Downloaded!!")