# ⚙️ Industrial AI — Predictive Maintenance & Early Fault Detection

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.14-blue?logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Status-In%20Progress-yellow](https://img.shields.io/badge/Status-In%20Progress-yellow)" /> \</p>

## 📌 Project Overview

This project explores the application of Artificial Intelligence and Machine Learning techniques for **predictive maintenance and early anomaly detection** in industrial hydraulic systems.

By analyzing sensor measurements, the project aims to identify abnormal operating conditions and classify the condition of the cooling system.

## 🎯 Project Objectivess

- 🔍 Detect abnormal operating conditions.
- ⚙️ Analyze industrial sensor measurements.
- 🤖 Develop Machine Learning models.
- 📊 Evaluate model performance.
- 🚨 Support early identification of component degradation.

## 📂 Dataset

**Condition Monitoring of Hydraulic Systems — UCI Machine Learning Repository**

| Dataset Information   | Description                 |
| --------------------- | --------------------------- |
| 🔢 Operating cycles   | 2,205                       |
| 📡 Sensor channels    | 17                          |
| 📊 Extracted features | 85                          |
| 🏭 Application        | Hydraulic system monitoring |

## 🧠 Machine Learning Models

| Model               | Purpose                                      |
| ------------------- | -------------------------------------------- |
| 🌲 Isolation Forest | Unsupervised anomaly detection               |
| 🌳 Random Forest    | Cooler condition classification              |
| 🔄 Autoencoder      | Anomaly detection using reconstruction error |

## 🔬 Methodology

### 1️⃣ Data Preprocessing

- Load sensor measurements.
- Extract statistical features: Mean, Standard Deviation, Minimum, Maximum and Median.
- Prepare component condition labels.
- Check data quality.

### 2️⃣ Model Development

- Train Isolation Forest.
- Train Random Forest.
- Train an Autoencoder-like reconstruction model.

### 3️⃣ Model Evaluation

- Confusion Matrix.
- Precision, Recall and F1-score.
- Cross-validation for Random Forest.

### 4️⃣ Results & Export

- Save trained models.
- Generate predictions.
- Export results into CSV format.

## 🗂️ Project Structure

```text
Industrial_AI_Predictive_Maintenance/
│
├── 📁 data/
│   ├── 📁 raw/
│   └── 📁 processed/
│
├── 📁 models/
│   └── industrial_ai_models.pkl
│
├── 📁 notebooks/
│
├── 📁 src/
│   ├── preprocessing.py
│   ├── anomaly_detection.py
│   ├── prediction.py
│   ├── utils.py
│   └── main.py
│
├── 📁 dashboard/
├── 📁 reports/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 🛠️ Technologies & Tools

\<p>   \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white](https://img.shields.io/badge/NumPy-013243?style=for-the-badge\&logo=numpy\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white](https://img.shields.io/badge/Git-F05032?style=for-the-badge\&logo=git\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" /> \</p>

## 🚀 Installation & Usage

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
cd Industrial_AI_Predictive_Maintenance
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Add the dataset**

Download the UCI dataset and place its files inside `data/raw/`.

**4. Run the pipeline**

```bash
python src/main.py
```

📄 The generated predictions are exported to:

`data/processed/industrial_ai_results.csv`

## 📈 Project Status

- [x] Data preprocessing
- [x] Feature extraction
- [x] Isolation Forest
- [x] Random Forest
- [x] Autoencoder-like anomaly detection
- [x] Model saving
- [x] Python prediction pipeline
- [ ] Power BI dashboard
- [ ] Final project documentation

## 👩‍💻 Author

**Ahlam Fathi**

Master's Student in Mathematics & Artificial Intelligence

---

⭐ If you find this project interesting, feel free to explore the repository!
