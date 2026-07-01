# 🍱 NutriVision — AI Food Detection

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![YOLOv11](https://img.shields.io/badge/YOLOv11-Ultralytics-purple?style=flat-square)
![Gradio](https://img.shields.io/badge/Gradio-UI-green?style=flat-square)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Spaces-yellow?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-red?style=flat-square)

Real-time food detection system built with a custom-trained **YOLOv11** model. Upload any food image to instantly detect and label food items with bounding boxes, using an adjustable confidence threshold.

🚀 **Live Demo:** [Hugging Face Spaces](https://huggingface.co/spaces/d1wash/nutrivision)

---

## ✨ Features

- 🔍 **Real-time Food Detection** — YOLOv11 fine-tuned on 16,000+ images across 51 food classes
- 🎚️ **Adjustable Confidence Threshold** — tune detection sensitivity live via slider
- 📋 **Detected Items Summary** — clean list of detected items with counts
- ⬇️ **Downloadable Results** — save the annotated detection image
- 🌓 **Light/Dark Theme Toggle**
- ⚡ **Fast Inference** — ~12–15ms per image

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Object Detection | YOLOv11n (Ultralytics) |
| UI Framework | Gradio |
| Deployment | Hugging Face Spaces |
| Training | Google Colab (T4 GPU) |
| Dataset | Roboflow — 16,795 images, 51 classes |

---

## 📈 Model Performance

- mAP50: *(fill in your validation score here)*
- Training epochs: 25
- Image size: 512×512
- Batch size: 32

---

## 🗺️ Roadmap

- [ ] Per-item calorie & macro estimation via LLM (Groq/Gemini)
- [ ] AI-generated meal health verdict
- [ ] Structured nutrition breakdown table

---

## 🚀 Running Locally

```bash
pip install -r requirements.txt
python app.py
```

Make sure `best.pt` (trained model weights) is present in the same directory as `app.py`.

---

## 👤 Author

Built by **Diwash Adhikari**
