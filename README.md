🧠 ML Model Trainer

An interactive web application that allows users to "upload their own datasets", "train machine learning models automatically", "view evaluation results", and "download trained models" — all without writing a single line of code!

This project is designed to simplify model experimentation and learning by providing a "no-code ML training interface" for beginners, students, and researchers.


🚀 Features

📂 Dataset Upload: Upload CSV datasets directly from your local system.
⚙️ Model Selection: Choose from multiple algorithms such as:

   Logistic Regression
   Decision Tree
   Random Forest
   Support Vector Machine (SVM)
   K-Nearest Neighbors (KNN)
📊 Automatic Preprocessing: Handles missing values, encodes categorical columns, and scales numeric features.
🧩 Model Training: Trains your selected model and displays accuracy, precision, recall, and F1-score.
📈 Visualization: Displays confusion matrix, ROC curve, and performance charts.
💾 Model Download: Download your trained model as a `.pkl` file.
🔮 Prediction Interface: Use the trained model to make new predictions.



🧱 Project Architecture

ML-Model-Trainer/
│
├── app.py                    # Streamlit main app
├── utils/
│   ├── preprocessing.py       # Data cleaning, encoding, and scaling
│   ├── model_training.py      # Model selection and training logic
│   ├── evaluation.py          # Evaluation metrics and plots
│
├── models/
│   └── saved_models/          # Directory for trained model storage
│
├── data/
│   └── sample_dataset.csv     # Example dataset for testing
│
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation



⚙️ Installation & Setup

Prerequisites

Python 3.10 or above
pip package manager

Steps

bash
1️⃣ Clone this repository
git clone https://github.com/yashpatilthethinker/ML-Model-Trainer.git
cd ML-Model-Trainer

2️⃣ Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate      
# OR
source venv/bin/activate   

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the Streamlit app
streamlit run app.py
```

🧩 How It Works

1. Upload a CSV dataset.
2. Select your target variable (column to predict).
3. Choose an algorithm from the dropdown.
4. Click on Train Model — training starts automatically.
5. View evaluation metrics and performance charts.
6. Download the trained model for reuse.

---

📊 Example Output

After training, the app displays:

Model Accuracy
Confusion Matrix
Classification Report
ROC Curve
Training Logs

🔮 Future Enhancements

🧠 Deep Learning Extension: Add CNN support for image datasets (attendance recognition).
☁️ Model Hosting: Enable API-based prediction endpoints using Flask or FastAPI.
🌐 User Accounts: Allow model history and session management.
📦 AutoML Feature: Suggest the best algorithm based on dataset characteristics.


🧑‍💻 Tech Stack

| Component     | Technology                  |
| ------------- | --------------------------- |
| Frontend      | Streamlit                   |
| Backend       | Python                      |
| ML Library    | scikit-learn, pandas, numpy |
| Visualization | matplotlib, seaborn         |
| Model Storage | joblib / pickle             |


👨‍💻 Author

Yash Patil
B.Tech (AI & ML) — GH Raisoni College of Engineering & Management, Jalgaon
Passionate about building AI-powered tools for automation and education.

🌐 GitHub: [https://github.com/yashpatilthethinker]
📧 Email: [yashpatil7157@gmail.com]


📜 License

This project is licensed under the MIT License — you’re free to use, modify, and distribute with attribution.

---

Would you like me to include a section for the upcoming CNN-based attendance recognition module (like “Advanced Version – Coming Soon”) inside the README too?
That way, your repo will look more future-focused.
