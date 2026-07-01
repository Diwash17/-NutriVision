# 🍱 NutriVision — Food Detection & Calorie Estimator

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![YOLOv11](https://img.shields.io/badge/YOLOv11-Ultralytics-purple?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-LLaMA%203.1-orange?style=flat-square)
![Gradio](https://img.shields.io/badge/Gradio-UI-green?style=flat-square)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Spaces-yellow?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-red?style=flat-square)

Real-time food detection and intelligent calorie estimation system built with **YOLOv11** and **Groq LLaMA 3.1**. Upload any food image to instantly detect food items, get per-item calorie and macro breakdown, and receive an AI-generated health verdict.

🚀 **Live Demo:** [HuggingFace Spaces](https://huggingface.co/spaces/d1wash/nutrivision) *(coming soon)*

---

## ✨ Features

- 🔍 **Real-time Food Detection** — YOLOv11 fine-tuned on 16,000+ images across 51 food classes
- 🔥 **Calorie Estimation** — Per-item calorie count powered by Groq LLaMA 3.1
- 💪 **Macro Breakdown** — Protein, carbs, and fat per detected item
- 🍽️ **Portion Size Selector** — Small / Medium / Large multiplier
- 🧠 **AI Health Verdict** — LLM-generated health score (1-10) and meal assessment
- 📊 **Clean Results Table** — Structured breakdown with totals
- ⚡ **Ultra-fast Inference** — Groq's low-latency API for near-instant nutrition data

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Object Detection | YOLOv11n (Ultralytics) |
| LLM Inference | Groq API — LLaMA 3.1 8B Instant |
| UI Framework | Gradio |
| Deployment | HuggingFace Spaces |
| Training | Google Colab (T4 GPU) |
| Dataset | Roboflow — 16,795 images, 51 classes |

---

