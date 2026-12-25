# ⚡ Smart Home Electricity Bill Prediction

## 📌 Project Overview

Smart Home Electricity Bill Prediction is a Machine Learning-based web application designed to predict electricity bills based on household appliance usage and consumption patterns.

The application uses a trained ML model and an interactive Streamlit interface to provide quick electricity bill predictions.

**Developed by:** Er Pavan Sain

## 🎯 Objectives

- Predict household electricity bills using Machine Learning.
- Analyze electricity consumption patterns.
- Estimate electricity costs based on appliance usage.
- Provide a user-friendly web application using Streamlit.

## 🛠️ Technologies & Tools Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Data Manipulation:** Pandas, NumPy
- **Web Framework:** Streamlit
- **Model Serialization:** Joblib
- **Development Environment:** JupyterLab

## 📊 Input Features

The model uses the following nine features:

| Feature | Description |
|---|---|
| Fan | Fan-related input |
| Refrigerator | Refrigerator-related input |
| AirConditioner | AC-related input |
| Television | Television-related input |
| Monitor | Monitor-related input |
| MotorPump | Motor pump-related input |
| Month | Month code |
| City | City code |
| MonthlyHours | Monthly usage hours |

## ⚙️ Project Workflow

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Preparation and Encoding
5. Machine Learning Model Training
6. Model Saving using Joblib
7. Streamlit Web Application Development
8. Electricity Bill Prediction

## 📂 Project Structure

```text
Electricity_bill_prediction/
│
├── electric.py
├── model.pkl
├── requirements.txt
└── README.md
```

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Directory

```bash
cd Electricity_bill_prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run electric.py
```

## 💻 Application Features

- Interactive user input interface.
- Household appliance usage details.
- Month and city selection through numerical codes.
- Machine Learning-based bill prediction.
- Instant prediction results.
- Easy-to-use Streamlit interface.

## 📈 Expected Output

The application displays the predicted electricity bill in Indian Rupees (₹) based on the input features.

## 🔮 Future Improvements

- Integration of real-time electricity tariff data.
- Support for different Indian electricity boards.
- Electricity consumption visualization.
- Monthly and yearly bill analysis.
- Improved prediction accuracy using advanced ML algorithms.

## 👨‍💻 Author

**Er Pavan Sain**

B.Tech | Computer Science & Engineering

Interested in Data Science, Artificial Intelligence, and Machine Learning.

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

**Made with ❤️ using Python, Machine Learning & Streamlit.**
