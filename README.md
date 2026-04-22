# ECE 381 — Applied Machine Learning

A semester of hands-on ML covering everything from regression basics to deploying a real-time computer vision system on edge hardware. The course built up to a final project where I shipped a working obstacle avoidance robot — no simulation, actual hardware.

---

## Final Project: Real-Time Obstacle Avoidance System

> Jetson Nano + ResNet18 + Pygame + Sockets = a robot that dodges things in real time

| Jetson Nano running the live inference | Pygame visualization + Jupyter notebook |
|---|---|
| ![Jetson Nano setup](assets/jetson_setup.png) | ![Pygame simulation](assets/pygame_sim.png) |

### What it does

- **Live camera inference** — ResNet18 classifies each frame into one of three states: `Obstacle Left`, `Obstacle Right`, or `Obstacle Front`
- **Socket bridge** — the Jetson streams predictions over a local socket to a Pygame visualization running in real time
- **Adaptive path planning** — the system picks a dodge direction and updates dynamically as the scene changes
- **Visual feedback** — a directional triangle in the Pygame window shows the avoidance direction at 60 FPS

### Stack

`Python` · `PyTorch` · `ResNet18` · `Jetson Nano` · `JetCam` · `Pygame` · `Sockets`

### Key results

- Improved obstacle avoidance success rate through iterative training on collected edge-case data
- Reduced collision events by tuning classification confidence thresholds
- End-to-end latency low enough for smooth real-time response

### Files

| File | Description |
|------|-------------|
| [FinalProjectECE381.ipynb](Final%20Project/FinalProjectECE381.ipynb) | Main notebook — data collection, ResNet18 training, live inference + socket client |
| [FinalProject381PygameScript.py](Final%20Project/FinalProject381PygameScript.py) | Pygame server script — receives predictions and renders visualization |
| [Final Project Report.pdf](Final%20Project/Final%20Project%20Report.pdf) | Full write-up |

---

## Course Labs

### Lab 1 — Regression
Intro to supervised learning. Built and evaluated regression models, explored feature relationships, got comfortable with the ML workflow in Python.

[Lab1_Regression.pdf](Lab1_Regression.pdf)

---

### Lab 2 — Reinforcement Learning
Implemented a Policy Gradient agent to solve the LunarLander-v2 environment from OpenAI Gym. The network was a 4-layer MLP (8 → 256 → 128 → 64 → 4) trained over 500 batches.

[Lab2_Reinforcement_Learning.ipynb](Lab%202/Lab2_Reinforcement_Learning.ipynb) · [Lab2_Reinforcement_Learning.pdf](Lab%202/Lab2_Reinforcement_Learning.pdf)

---

### Lab 3 — Jetson Nano (Parts 1 & 2)
Hands-on labs deploying ML models directly on the Jetson Nano. Covered camera setup, model inference on-device, and working with NVIDIA's edge AI toolchain.

[Jetson_Nano_Lab3.1.pdf](Jetson_Nano_Lab3.1.pdf) · [Jetson_Nano_Lab3.2.pdf](Jetson_Nano_Lab3.2.pdf)

---

## Tech Used Across the Course

- **PyTorch** — model building and training
- **Jupyter / Google Colab** — development environment
- **NVIDIA Jetson Nano** — edge inference
- **OpenAI Gym** — RL environments
- **Pygame** — custom simulation visualization
- **Python** — everything else
