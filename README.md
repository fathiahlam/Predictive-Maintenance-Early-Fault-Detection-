# ⚙️ Industrial AI — Predictive Maintenance & Early Fault Detection

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-In%20Progress-yellow" />
</p>

## 📌 Project Overview

This project explores the use of Artificial Intelligence and Machine Learning techniques for **condition monitoring, anomaly detection, and predictive maintenance** in hydraulic systems.

Using sensor measurements collected from a hydraulic test rig, the project aims to identify abnormal operating conditions and classify the condition of the cooling system.

## 🎯 Project Objectives

- 🔍 Detect abnormal operating conditions.
- 📡 Analyze industrial sensor measurements.
- 🤖 Develop Machine Learning models for condition monitoring.
- ⚙️ Classify cooling system conditions.
- 📊 Generate predictions and export results.

## 📂 Dataset

**Condition Monitoring of Hydraulic Systems**

The dataset is sourced from the UCI Machine Learning Repository.

| Dataset Information | Description |
|---|---|
| 🔢 Operating cycles | 2,205 |
| 📡 Sensor channels | 17 |
| 📊 Extracted features | 85 |
| 🏭 Application | Hydraulic system monitoring |

📎 [Dataset — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems)

## 🧠 Machine Learning Models

| Model | Purpose |
|---|---|
| 🌲 Isolation Forest | Unsupervised anomaly detection |
| 🌳 Random Forest | Cooler condition classification |
| 🔄 Autoencoder-like Model (MLPRegressor) | Anomaly Detection using Reconstruction Error |

## 🔬 Methodology

### 1️⃣ Data Preprocessing
- Load sensor measurements.
- Extract statistical features: Mean, Standard Deviation, Minimum, Maximum and Median.
- Prepare component condition labels.
- Build the feature matrix.

### 2️⃣ Model Development
- Train an Isolation Forest model.
- Develop a Random Forest classifier.
- Train an MLPRegressor-based reconstruction model for anomaly detection.

### 3️⃣ Model Evaluation
- Confusion Matrix.
- Precision, Recall and F1-score.
- Cross-validation for Random Forest.

### 4️⃣ Prediction Pipeline
- Load the saved Machine Learning models.
- Process sensor measurements.
- Generate anomaly detection and classification results.
- Export predictions into CSV format.

## 🗂️ Project Structure

```text
Industrial_AI_Predictive_Maintenance/
│
├── 📁 data/
│   ├── 📁 raw/              # Dataset files (download separately)
│   └── 📁 processed/        # Generated prediction results
│
├── 📁 models/
│   └── industrial_ai_models.pkl
│
├── 📁 src/
│   ├── preprocessing.py
│   ├── anomaly_detection.py
│   ├── prediction.py
│   ├── utils.py
│   └── main.py
│
├── 📁 dashboard/            # Power BI dashboard (planned)
├── 📁 reports/
├── 📁 notebooks/
│
├── 01_data_understanding.ipynb
├── .gitignore
├── requirements.txt
└── Readme.md
```

## 🛠️ Technologies & Tools

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</p>

## 🚀 Installation & Usage

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd industrial-ai-predictive-maintenance
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the dataset

Download the hydraulic systems dataset from the UCI repository and place the extracted `.txt` files inside:

```text
data/raw/
```

### 4. Run the prediction pipeline

```bash
python src/main.py
```

📄 The generated predictions will be saved in:

```text
data/processed/industrial_ai_results.csv
```

## 📈 Project Progress

- [x] Data preprocessing
- [x] Statistical feature extraction
- [x] Isolation Forest anomaly detection
- [x] Random Forest classification
- [x] Reconstruction-based anomaly detection
- [x] Model saving
- [x] Python prediction pipeline
- [ ] Power BI dashboard
- [ ] Final documentation

## ⚠️ Project Scope
This project focuses on identifying abnormal operating conditions in a hydraulic test rig. It does not claim to predict the exact time of a future machine failure.

👩‍💻 Author

Ahlam Fathi

Master's Student in Digital Engineering & Artificial Intelligence

⭐ If you find this project interesting, feel free to explore the repository!
