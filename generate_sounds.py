import wave
import struct
import math
import random
import os

def save_wav(filename, samples, sample_rate=44100):
    with wave.open(filename, 'w') as f:
        f.setnchannels(1) # mono
        f.setsampwidth(2) # 16-bit
        f.setframerate(sample_rate)
        for s in samples:
            # clamp to 16-bit limits
            val = int(max(-32768, min(32767, s * 32767)))
            f.writeframesraw(struct.pack('<h', val))

def generate_accel():
    samples = []
    sr = 44100
    duration = 0.5
    for i in range(int(sr * duration)):
        t = i / sr
        freq = 60 + 100 * (t / duration)
        s = math.sin(2 * math.pi * freq * t) * 0.3 # Sawtooth mapping would be better but sin is ok
        samples.append(s)
    save_wav("gas.wav", samples)

def generate_brake():
    samples = []
    sr = 44100
    duration = 0.3
    for i in range(int(sr * duration)):
        # noise mixed with high frequency screech
        t = i / sr
        noise = random.uniform(-1, 1) * 0.2
        screech = math.sin(2 * math.pi * 800 * t) * 0.2
        samples.append(noise + screech)
    save_wav("brake.wav", samples)

def generate_crash():
    samples = []
    sr = 44100
    duration = 0.4
    for i in range(int(sr * duration)):
        # Decaying noise
        decay = max(0, 1 - (i / (sr * duration)))
        noise = random.uniform(-1, 1) * 0.8 * decay
        samples.append(noise)
    save_wav("crash.wav", samples)

def generate_finish():
    samples = []
    sr = 44100
    # C major progression
    notes = [523.25, 659.25, 783.99, 1046.50]
    for i in range(int(sr * 0.8)):
        t = i / sr
        idx = int(t * 10) % len(notes) if t < 0.6 else 3
        freq = notes[min(int(t / 0.15), 3)]
        s = math.sin(2 * math.pi * freq * t) * 0.4
        samples.append(s)
    save_wav("finish.wav", samples)

if __name__ == "__main__":
    generate_accel()
    generate_brake()
    generate_crash()
    generate_finish()
    print("Sound synthetic files generated.")
