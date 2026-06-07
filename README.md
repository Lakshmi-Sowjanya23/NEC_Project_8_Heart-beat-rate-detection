# Heart Rate Detection Using Eye Region 

# Output


<p align="center">
  <img src="output.png" width="900">
</p>


A real-time heart rate detection system that estimates heart rate (BPM) using remote photoplethysmography (rPPG) from the eye region. The system uses OpenCV for face and eye detection, signal processing techniques for BPM estimation, and a Flask-based web dashboard for visualization.

---

## Features

* Real-time webcam feed
* Face detection using Haar Cascade
* Eye-region-based signal extraction
* Green channel intensity analysis
* FFT-based BPM estimation
* BPM smoothing for stability
* Heart rate status classification
* Accuracy estimation
* Interactive web dashboard
* Live BPM graph visualization
* Modern dark-themed UI

---

## Project Structure

```
Heart Beat Rate Detection
│
├── app.py
├── README.md
├── requirements.txt
│
├── static
│   ├── style.css
│   └── script.js
│
├── templates
│   └── index.html
│
└── utils
    ├── __init__.py
    ├── bpm_estimator.py
    ├── camera.py
    ├── confidence_calculator.py
    ├── eye_detector.py
    ├── face_detector.py
    ├── face_tracker.py
    ├── signal_processor.py
    └── data_store.py
```

---

## Technologies Used

* Python
* Flask
* OpenCV
* NumPy
* SciPy
* Chart.js
* HTML
* CSS
* JavaScript

---

## Working Principle

1. Capture live video using webcam.
2. Detect face using Haar Cascade.
3. Detect left and right eye regions.
4. Extract green channel intensity values.
5. Maintain signal buffer.
6. Apply FFT to estimate dominant frequency.
7. Convert frequency to BPM.
8. Smooth BPM values.
9. Display status, accuracy, frequency, and BPM.
10. Visualize heart rate variations using a live graph.

---

## Heart Rate Classification

| BPM Range | Status |
| --------- | ------ |
| < 60      | LOW    |
| 60 - 100  | NORMAL |
| > 100     | HIGH   |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/heart-rate-detection-using-eye-region-and-rppg.git
```

### Create Virtual Environment

```bash
py -3.11 -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Project

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## Dashboard Preview

* Webcam feed with face and eye detection.
* Status, accuracy, frequency, and BPM display.
* Live BPM graph.
* Interactive web-based interface.

---

## Future Enhancements

* Improved rPPG signal processing.
* Deep learning-based eye tracking.
* Better BPM stability.
* Data logging and history analysis.
* Multi-person support.
* Mobile application integration.

---

## Author

**Somula Lakshmi Sowjanya**

B.Tech Artificial Intelligence and Machine Learning
