# 🚗 Racing Physics Game (Velocity Learning)

## 🎯 Objective

Membangun game sederhana berbasis Pygame untuk memahami konsep:

* Kecepatan (velocity)
* Percepatan (acceleration)
* Gesekan (friction)
* Arah gerak (vector)

---

## 🧠 Konsep Fisika

### 1. Velocity

Velocity adalah besaran vektor:
v = (vx, vy)

Speed (kelajuan):
|v| = sqrt(vx² + vy²)

---

### 2. Acceleration

Perubahan velocity:
vx += ax * dt
vy += ay * dt

---

### 3. Position Update

x += vx * dt
y += vy * dt

---

### 4. Friction

Untuk simulasi realistis:
vx *= 0.98
vy *= 0.98

---

## 🎮 Gameplay

* Player mengontrol mobil dari atas (top-down)
* Mobil tidak langsung berhenti (ada inertia)
* Mobil bisa:

  * Akselerasi
  * Berbelok
  * Melambat karena gesekan

---

## 🎹 Controls

| Key | Action          |
| --- | --------------- |
| ↑   | Accelerate      |
| ↓   | Brake / Reverse |
| ←   | Turn Left       |
| →   | Turn Right      |
| R   | Reset           |

---

## 🧱 Struktur Project

```
project/
│
├── main.py
├── car.py
├── settings.py
├── utils.py
└── init.md
```

---

## ⚙️ Environment

* Python via `.venv`
* Pygame sudah terinstall

Run:

```
python main.py
```

---

## 📌 Target Output

* Mobil bergerak dengan physics dasar
* Ada velocity vector
* Ada informasi:

  * Speed
  * vx, vy
* Gerakan terasa smooth (gunakan delta time)

---

## 🚀 Future Improvements

* Drift physics
* Track dengan collision
* AI opponent
* Lap timing
* Multiplayer lokal

---

## 🧪 Debug Tips

* Jika gerakan terlalu cepat → kecilkan acceleration
* Jika terlalu licin → tambah friction
* Jika tidak stabil → cek dt (delta time)

---

## 💡 Catatan

Fokus utama project ini adalah edukasi fisika, bukan realism penuh.
