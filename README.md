# 🌸 BloomFX
## 📸 Preview

### Closed Flower

![Closed Flower](assets/BloomFX-ClosedFlower.jpeg)

### Bloomed Flower

![Bloomed Flower](assets/BloomFX-OpenedFlower.jpeg)

---

## 🎥 Demo

Download and watch the demo here:

[▶️ BloomFX Demo Video](assets/BloomFX.mp4)
<p align="center">
  <h3 align="center">Real-Time Procedural AR Flower Generation System</h3>
  <p align="center">
    Built using <strong>Python</strong>, <strong>OpenCV</strong>, <strong>MediaPipe</strong>, and <strong>Computer Vision</strong>
  </p>
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)

</p>

---

## 📖 Overview

BloomFX is a real-time Augmented Reality (AR) application that procedurally generates an animated flowering plant beside a user's hand using computer vision.

Unlike conventional AR projects that rely on static flower images, BloomFX creates every visual element procedurally—from the stem and branches to leaves and flower petals—using mathematical curves and geometry.

The application detects a user's hand through MediaPipe, animates plant growth in real time, and enables interactive flower blooming through finger gestures.

---

## 🎥 Demo

> **Demo video and GIF will be added soon.**

<!-- Replace with this after creating your GIF

<p align="center">
<img src="assets/demo.gif" width="750">
</p>

-->

---

## 📸 Screenshots

> Screenshots will be added soon.

<!-- Example

<p align="center">
<img src="assets/screenshot1.png" width="750">
</p>

<p align="center">
<img src="assets/screenshot2.png" width="750">
</p>

-->

---

# ✨ Features

- 🌱 Real-time procedural plant growth
- ✋ Live hand tracking using MediaPipe
- 🌿 Curved Bézier stem generation
- 🌳 Dynamic branch generation
- 🍃 Animated leaf growth
- 🌸 Procedural flower generation
- 🌺 Gesture-controlled flower blooming
- ✨ Particle effects during growth
- 🎥 Live webcam rendering
- ⚡ Smooth real-time animation

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| OpenCV | Computer Vision & Rendering |
| MediaPipe | Hand Tracking |
| cvzone | Hand Detection Utilities |
| NumPy | Mathematical Computation |
| Pygame | Graphics Utilities |

---

# ⚙️ How It Works

1. The webcam captures live video.
2. MediaPipe detects the user's hand.
3. The palm position is used as the plant's origin.
4. A curved procedural stem grows using Bézier curves.
5. Branches emerge dynamically from the stem.
6. Leaves appear progressively.
7. Flowers bloom at branch tips.
8. The distance between the thumb and index finger controls the blooming animation.
9. Particle effects enhance the growth process.

---

# 📂 Project Structure

```
BloomFX
│
├── animation
│   ├── growth.py
│   └── particles.py
│
├── camera
│   └── camera.py
│
├── flower
│   ├── stem.py
│   ├── branch.py
│   ├── leaf.py
│   ├── bud.py
│   ├── flower.py
│   └── petal.py
│
├── gesture
│   └── gesture.py
│
├── graphics
│   └── engine.py
│
├── tracker
│   └── hand_tracker.py
│
├── utils
│   └── curve.py
│
├── assets
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/BloomFX.git
```

Navigate into the project

```bash
cd BloomFX
```

Install the required dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python main.py
```

---

# 🎯 Learning Outcomes

This project provided practical experience in:

- Computer Vision
- Hand Tracking
- Procedural Graphics
- Bézier Curve Modeling
- Real-Time Animation
- Gesture Recognition
- Object-Oriented Programming
- OpenCV Application Development

---

# 💡 Future Improvements

- 🌼 Multiple flower species
- 🌬 Wind animation
- 🌙 Dynamic lighting
- 🎨 Custom flower colors
- 🌳 Multiple plants
- 🦋 Nature-themed visual effects
- 🌎 Background segmentation
- 🥽 Full AR scene interaction

---

# 👨‍💻 Author

**Jagath**

B.Tech – Computer Science & Engineering (AI & ML)

---

# ⭐ Show Your Support

If you found this project interesting or useful, consider giving it a ⭐ on GitHub!

It helps others discover the project and motivates further improvements.

---

<p align="center">
Made with ❤️ using Python and Computer Vision
</p>
