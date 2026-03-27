import pygame
import os
import wave
import struct
import math
import random

class AudioManager:
    def __init__(self):
        try:
            pygame.mixer.init()
            self.initialized = True
        except Exception:
            self.initialized = False
            return
            
        self.sounds = {}
        
        # Ensure sounds exist. If not, generate them on the fly!
        if not os.path.exists("gas.wav") or not os.path.exists("crash.wav"):
            self._generate_synthetic_sounds()
            
        try:
            self.sounds['gas'] = pygame.mixer.Sound("gas.wav")
            self.sounds['brake'] = pygame.mixer.Sound("brake.wav")
            self.sounds['crash'] = pygame.mixer.Sound("crash.wav")
            self.sounds['finish'] = pygame.mixer.Sound("finish.wav")
            
            # Set relative volumes
            self.sounds['gas'].set_volume(0.2)
            self.sounds['brake'].set_volume(0.3)
            self.sounds['crash'].set_volume(0.6)
            self.sounds['finish'].set_volume(0.5)
        except Exception as e:
            print("Audio unable to load:", e)
            self.initialized = False
            
        self.last_gas_time = 0
        self.last_brake_time = 0
        
    def play_gas(self):
        if not self.initialized: return
        t = pygame.time.get_ticks()
        # Prevent spamming the sound buffer too rapidly
        if 'gas' in self.sounds and t - self.last_gas_time > 100:
            self.sounds['gas'].stop() # Stop previous instance if still playing
            self.sounds['gas'].play()
            self.last_gas_time = t
            
    def play_brake(self):
        if not self.initialized: return
        t = pygame.time.get_ticks()
        if 'brake' in self.sounds and t - self.last_brake_time > 100:
            self.sounds['brake'].stop() # Stop previous instance if still playing
            self.sounds['brake'].play()
            self.last_brake_time = t
            
    def play_crash(self):
        if not self.initialized: return
        if 'crash' in self.sounds:
            # stop any overlapping crashes
            self.sounds['crash'].stop()
            self.sounds['crash'].play()
            
    def play_finish(self):
        if not self.initialized: return
        if 'finish' in self.sounds:
            self.sounds['finish'].play()

    def _save_wav(self, filename, samples, sr=44100):
        with wave.open(filename, 'w') as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(sr)
            for s in samples:
                val = int(max(-32768, min(32767, s * 32767)))
                f.writeframesraw(struct.pack('<h', val))

    def _generate_synthetic_sounds(self):
        sr = 44100
        # Gas: Low humming synth
        samples = []
        for i in range(int(sr * 0.5)):
            t = i / sr
            freq = 60 + 60 * (t / 0.5)
            s = math.sin(2 * math.pi * freq * t) * 0.4
            samples.append(s)
        self._save_wav("gas.wav", samples)

        # Brake: High pitched screech + noise
        samples = []
        for i in range(int(sr * 0.3)):
            t = i / sr
            noise = random.uniform(-1, 1) * 0.2
            screech = math.sin(2 * math.pi * 900 * t) * 0.2
            samples.append(noise + screech)
        self._save_wav("brake.wav", samples)

        # Crash: Burst of decaying noise
        samples = []
        for i in range(int(sr * 0.4)):
            t = i / sr
            decay = max(0, 1 - (t / 0.4))
            noise = random.uniform(-1, 1) * 0.8 * decay
            samples.append(noise)
        self._save_wav("crash.wav", samples)

        # Finish: Happy arpeggio
        samples = []
        notes = [523.25, 659.25, 783.99, 1046.50]
        for i in range(int(sr * 0.8)):
            t = i / sr
            idx = int(t * 10) % len(notes) if t < 0.6 else 3
            freq = notes[min(int(t / 0.15), 3)]
            s = math.sin(2 * math.pi * freq * t) * 0.4
            samples.append(s)
        self._save_wav("finish.wav", samples)
