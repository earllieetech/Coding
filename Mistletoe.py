import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("\n""Hey, love", 0.11),
        ("The wisemen followed a star", 0.07),
        ("The way I followed my heart", 0.09),
        ("And it led me to a miracle""\n", 0.13),
        ("Hey, love", 0.11),
        ("Don't you buy me nothing", 0.08),
        ("'Cause I am feeling one thing", 0.10),
        ("Your lips on my lips", 0.13),
        ("That's merry, merry Christmas", 0.05),
    ]
    
    delays = [0.3, 2.3, 5.0, 8.9, 10.1, 14.0, 14.9, 19.5, 23.0]
    
    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()