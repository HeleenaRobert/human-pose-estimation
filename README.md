# Human Pose Estimation using MediaPipe

![Banner](assets/banner.png)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Latest-green.svg)](https://opencv.org/)
[![Mediapipe](https://img.shields.io/badge/Mediapipe-Latest-orange.svg)](https://mediapipe.dev/)
![Made with Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-lightpink)
[![By HeleenaRobert](https://img.shields.io/badge/By-HeleenaRobert-purple?logo=github)](https://github.com/HeleenaRobert)

A Python project that uses **MediaPipe** for detecting and visualizing human pose landmarks in static images. This script displays pose estimations and saves annotated outputs automatically.

---

## ✨ Features

- Detects 33 human body landmarks using **MediaPipe Pose**.
- Visualizes:
  - **Landmarks only**
  - **Landmarks + Skeleton Connections**
- Auto-saves annotated outputs into `output/`.
- Prints landmark coordinates (example: hip positions).

---

## 📂 Folder Structure

```FS
human-pose-estimation/
│
├── pose_estimation.py
│
├── utils/
│   ├── draw_utils.py
│   └── pose_utils.py
│
├── input/
│   └── yoga.jpg
│
├── output/
│   ├── output_landmarks_yoga.png
│   └── output_fullpose_yoga.png
│
├── assets/
│   ├── banner.png
│   └── c0-m17-mediapipe-pose-landmarks.png
│ 
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 How It Works

1. Reads an input image from `input/`.
2. Uses MediaPipe Pose for landmark detection.
3. Draws pose landmarks and connections.
4. Displays and saves the annotated images into `output/`.

---

## **Mediapipe Pose Landmarks**

![Pose Landmarks](assets/c0-m17-mediapipe-pose-landmarks.png)

---

## 🖼 Sample Output

- **Landmarks Only:**  
  ![Landmarks](output/output_landmarks_yoga.png)

- **Landmarks + Connections:**  
  ![Full Pose](output/output_fullpose_yoga.png)

---

## 🔧 Installation

```bash
git clone https://github.com/HeleenaRobert/human-pose-estimation.git
cd human-pose-estimation
pip install -r requirements.txt
```

---

## ▶️ Usage

1. Place your input image inside the `input/` folder.
2. Run the script:

   ```bash
   python pose_estimation.py
   ```

3. Annotated outputs will be saved in `output/`.

---

## 📌 Notes

- You can change the input image by replacing or adding files in `input/`.
- Works on static images (useful for analyzing sports or postures).
- Console prints landmark coordinates (e.g., hip positions).

---

## 🛠 Technologies Used

- [Python 3.8+](https://www.python.org/)
- [OpenCV](https://opencv.org/)
- [MediaPipe Pose](https://mediapipe.dev/solutions/pose.html)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).

---

## 👩‍💻 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
