

import streamlit as st
import pandas as pd
from model_trainer import train_model

st.title("📊 ML Model Trainer")


uploaded_file = st.file_uploader("Upload your dataset (CSV format)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("Dataset loaded successfully!")
    st.write(df.head())

    
    target = st.selectbox("Select the target column", df.columns)

    
    model_name = st.selectbox("Choose a model to train", ["Logistic Regression", "Decision Tree", "Random Forest"])

    if st.button("Train Model"):
        with st.spinner("Training in progress..."):
            report, model_path = train_model(df, target, model_name)
        st.success("Model trained and saved!")
        st.write("📈 Model Report:", report)
        st.download_button("⬇️ Download Trained Model", data=open(model_path, 'rb'), file_name=model_path)
