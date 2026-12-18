# 🍷 Wine Quality Classifier

An interactive Machine Learning web application that predicts wine quality based on its physicochemical properties. Built with Python, Scikit-learn, and Streamlit.

\<p align="center">
&#x20; \<a href="[https://wine-quality-classifierr.streamlit.app/](https://wine-quality-classifierr.streamlit.app/)">
&#x20;   \<img src="[https://img.shields.io/badge/Live%20Demo-Open%20Application-brightgreen?style=for-the-badge&logo=streamlit](https://img.shields.io/badge/Live%20Demo-Open%20Application-brightgreen?style=for-the-badge\&logo=streamlit)" alt="Live Demo"/>
&#x20; \</a>
&#x20; \<a href="[https://github.com/vijayaragavan-dev/wine-quality-classifier](https://github.com/vijayaragavan-dev/wine-quality-classifier)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge\&logo=github)" alt="GitHub Repository"/>
&#x20; \</a>
\</p>

---

## 📌 Project Overview

Wine quality assessment can be approached using measurable physicochemical properties such as acidity, alcohol content, density, and sulphates.

This project uses a trained Machine Learning classification model to predict wine quality from these chemical measurements.

Users can enter the wine properties through an interactive web interface and receive an instant classification.

The application provides two prediction outcomes:

- **Good Quality Wine**
- **Bad Quality Wine**

The objective is to demonstrate how a trained Machine Learning model can be integrated into a web application and made accessible through a simple user interface.

## 🚀 Live Application

**Try the application here:**

[Wine Quality Classifier – Live Demo](https://wine-quality-classifierr.streamlit.app/)

## ✨ Key Features

- Interactive web interface built with Streamlit.
- Accepts 11 physicochemical input features.
- Real-time wine quality prediction.
- Uses a previously trained and serialized Machine Learning model.
- Simple and user-friendly input form.
- Displays clear prediction results.

## 🧪 Input Features

The application accepts the following 11 features:

| No. | Feature              | Description                        |
| --: | -------------------- | ---------------------------------- |
|   1 | Fixed Acidity        | Non-volatile acids present in wine |
|   2 | Volatile Acidity     | Volatile acids present in wine     |
|   3 | Citric Acid          | Citric acid content                |
|   4 | Residual Sugar       | Sugar remaining after fermentation |
|   5 | Chlorides            | Chloride content                   |
|   6 | Free Sulfur Dioxide  | Free sulfur dioxide concentration  |
|   7 | Total Sulfur Dioxide | Total sulfur dioxide concentration |
|   8 | Density              | Density of the wine                |
|   9 | pH                   | Acidity or alkalinity measurement  |
|  10 | Sulphates            | Sulphate concentration             |
|  11 | Alcohol              | Alcohol percentage                 |

## ⚙️ Machine Learning Workflow

The application follows this prediction workflow:

1. User enters the wine's physicochemical measurements.
2. The input values are organized into a Pandas DataFrame.
3. The saved Machine Learning model is loaded using Joblib.
4. The model processes the input features and generates a prediction.
5. The application displays the predicted wine quality category.

```text
User Input
    |
    v
11 Physicochemical Features
    |
    v
Pandas DataFrame
    |
    v
Trained ML Model
    |
    v
Classification Prediction
    |
    v
Good Quality / Bad Quality
```

## 🛠️ Technology Stack

| Technology                | Purpose                                 |
| ------------------------- | --------------------------------------- |
| Python                    | Core programming language               |
| Pandas                    | Input data handling                     |
| Scikit-learn              | Machine Learning model                  |
| Joblib                    | Model serialization and loading         |
| Streamlit                 | Interactive web application             |
| Git & GitHub              | Version control and source code hosting |
| Streamlit Community Cloud | Application deployment                  |

## 📂 Project Structure

```text
wine-quality-classifier/
│
├── app.py
│   └── Streamlit application and prediction logic
│
├── wine-quality-classifier.joblib
│   └── Trained Machine Learning model
│
├── requirements.txt
│   └── Python dependencies
│
├── .python-version
│   └── Python runtime configuration
│
└── README.md
    └── Project documentation
```

## 💻 Run Locally

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/vijayaragavan-dev/wine-quality-classifier.git
```

### 2. Navigate to the Project Directory

```bash
cd wine-quality-classifier
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 📦 Dependencies

The project uses the following Python packages:

```text
streamlit
numpy
pandas
scikit-learn==1.6.1
joblib
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

## 🎯 Project Objectives

- Apply Machine Learning classification to a practical problem.
- Work with physicochemical features as model inputs.
- Integrate a trained model into a web application.
- Understand model serialization and deployment.
- Build and deploy an interactive ML application.

## 🔮 Future Improvements

Potential enhancements for future versions include:

- Display prediction confidence or class probabilities.
- Add visualizations for input features.
- Provide feature importance analysis.
- Support batch predictions through CSV uploads.
- Improve input validation and user experience.
- Compare multiple classification algorithms.

## 👨‍💻 Author

**Vijayaragavan**

BE Computer Science and Engineering

Interested in Machine Learning, Deep Learning, and Artificial Intelligence.

- GitHub: [vijayaragavan-dev](https://github.com/vijayaragavan-dev)

---

## 📄 License

This project is available for educational and learning purposes. Add a license file to the repository if you want to specify formal permissions for reuse and distribution.

---

\<p align="center">   \<b>Built with Python, Machine Learning, and Streamlit.\</b>   \<br/>   If you find this project useful, consider giving the repository a ⭐. \</p>
