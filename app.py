import streamlit as st
import pickle
import pandas as pd

st.set_page_config(
    page_title="Salary Prediction",
    page_icon="💰"
)

with open(
    "salary_model.pkl",
    "rb"
) as f:

    model = pickle.load(f)

st.title(
    "💰 Salary Prediction App"
)

st.write(
    "Predict salary based on years of experience"
)

experience = st.slider(
    "Years of Experience",
    min_value=0,
    max_value=30,
    value=5
)

if st.button(
    "Predict Salary",
    use_container_width=True
):

    input_df = pd.DataFrame({
        "Experience":[experience]
    })

    prediction = model.predict(
        input_df
    )

    st.success(
        f"Predicted Salary: ₹{prediction[0]:,.0f}"
    )