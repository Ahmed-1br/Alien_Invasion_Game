"""
Program Name: Milky-way Protectors - Sound
Author: Ahmed Ibrahim
Purpose: Create the custom laser sound for Milky-way Protectors.
Starter Code: Excisting Alien invasion class tutorial project
Date Updated: November 15, 2026
"""

from pathlib import Path
import math
import struct
import wave

sound_dir = Path(__file__).resolve().parent / "sounds"
sound_dir.mkdir(exist_ok=True)

rate = 44100
duration = 0.18
frames = bytearray()
phase = 0.0

for i in range(int(rate * duration)):
    progress = i / (rate * duration)
    frequency = 1500 * (1 - progress) + 180
    phase += 2 * math.pi * frequency / rate
    volume = min(1, progress * 40) * (1 - progress) ** 2
    sample = int(16000 * volume * math.sin(phase))
    frames.extend(struct.pack("<h", sample))
with wave.open(str(sound_dir / "laser.wav"), "wb") as sound:
    sound.setnchannels(1)
    sound.setsampwidth(2)
    sound.setframerate(rate)
    sound.writeframes(bytes(frames))

print("Created sounds/laser.wav")
    
# Create the play button sound
duration = 0.15
frames = bytearray()

for i in range(int(rate * duration)):
    progress = i / (rate * duration)
    frequency = 880
    volume = 1 - progress
    sample = int(12000 * volume * math.sin(2 * math.pi * frequency * i / rate))
    frames.extend(struct.pack("<h", sample))

with wave.open(str(sound_dir / "play_button.wav"), "wb") as sound:
    sound.setnchannels(1)
    sound.setsampwidth(2)
    sound.setframerate(rate)
    sound.writeframes(bytes(frames))

print("Created sounds/play_button.wav")

# Create background music
duration = 8
frames = bytearray()

notes = [220, 261.63, 329.63, 392, 329.63, 261.63, 196, 261.63]

for i in range(int(rate * duration)):
    time = i / rate
    frequency = notes[int(time) % len(notes)]
    progress = time % 1
    volume = min(1, progress * 20) * (1 - progress)
    sample = int(5000 * volume * math.sin(
        2 * math.pi * frequency * time))
    frames.extend(struct.pack("<h", sample))

with wave.open(str(sound_dir / "background_music.wav"), "wb") as sound:
    sound.setnchannels(1)
    sound.setsampwidth(2)
    sound.setframerate(rate)
    sound.writeframes(bytes(frames))

print("Created sounds/background_music.wav")

# Create game-over music
duration = 3
frames = bytearray()

notes = [392, 329.63, 196]

for i in range(int(rate * duration)):
    time = i / rate
    frequency = notes[int(time) % len(notes)]
    progress = time % 1
    volume = min(1, progress * 20) * (1 - progress)
    sample = int(8000 * volume * math.sin(
        2 * math.pi * frequency * time))
    frames.extend(struct.pack("<h", sample))

with wave.open(str(sound_dir / "game_over.wav"), "wb") as sound:
    sound.setnchannels(1)
    sound.setsampwidth(2)
    sound.setframerate(rate)
    sound.writeframes(bytes(frames))

print("Created sounds/game_over.wav")