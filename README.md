# ✋ AirScroll — Gesture-Based Scrolling System

> Control your screen with natural hand movements. No touch required.

---

## 📌 Overview

While reading research papers, I ran into a small but frustrating problem — whenever I leaned back or sat away from my laptop, I had to constantly move forward just to scroll.

**AirScroll** solves this by turning your webcam into a gesture controller, allowing you to scroll using simple hand movements in real time.

---

## 🎯 Key Features

* ✋ **Gesture-Based Scrolling** — Control scroll with index finger movement
* 🎥 **Real-Time Hand Tracking** — Powered by computer vision
* ⚡ **Smooth Interaction** — Built-in filtering to reduce jitter
* 🧠 **Lightweight & Fast** — Runs efficiently on standard hardware

---

## 🛠️ Tech Stack

* Python
* OpenCV
* MediaPipe
* PyAutoGUI

---

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/gesture-scroll.git
cd gesture-scroll
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python main.py
```

### Controls:

* 👆 Move index finger **up/down** → Scroll
* ⛔ Press **ESC** → Exit

---

## 🧠 How It Works

1. Webcam captures real-time video feed
2. Hand landmarks are detected using MediaPipe
3. Index finger position is tracked frame-by-frame
4. Vertical movement is translated into scroll events

---

## 🚀 Future Improvements

* ✌️ Two-finger gesture to activate scrolling
* ✊ Fist gesture to pause interaction
* 🤏 Pinch gesture for zoom control
* 🎯 Gesture classification using ML models
* ⚡ Performance optimization (multi-threading)

---

## 📷 Demo

> *(Add a GIF here — this massively boosts project quality)*

---

## 📁 Project Structure

```
gesture-scroll/
│── main.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

## 🎯 Motivation

This project explores how computer vision can enable **natural, touchless human-computer interaction**, turning everyday actions into intuitive gestures.

---

## 📜 License

MIT License

---

## ⭐ Contributing

Feel free to fork this repo, open issues, or submit pull requests. Contributions are welcome!

---

## 🙌 Acknowledgements

* MediaPipe for real-time hand tracking
* OpenCV for computer vision tools
