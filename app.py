import streamlit as st
import pandas as pd
import joblib
st.set_page_config(
    page_title="wine Quality",
    page_icon="🍷"
)
@st.cache_resource
def load_model():
    return joblib.load("wine-quality-classifier.joblib")

model=load_model()

st.title("Wine quality check")

st.text("user inputs")

with st.form("inputs"):
    col1,col2=st.columns(2)
    with col1:
        fixed=st.number_input("Fixed acidity",min_value=3.0,max_value=16.0,value=7.4,step=0.1)
        volatile=st.number_input("Volatile acidity",min_value=0.0,max_value=2.0,value=0.5,step=0.01)
        chlorides=st.slider("Chlorides",min_value=0.0,max_value=2.0,value=0.08,step=0.01)
        freesulfur=st.number_input("Free sulfur dioxide",min_value=0.0,max_value=100.0,value=30.0,step=1.0)
        ph=st.slider("pH value",min_value=0.0,max_value=5.0,value=3.2,step=0.01)
        sulphates=st.slider("Sulphates",min_value=0.0,max_value=3.0,value=0.5,step=0.01)
    with col2:
        citric=st.number_input("Citric acid",min_value=0.0,max_value=2.0,value=0.3,step=0.01)
        residual=st.number_input("Residual sugar",min_value=0.0,max_value=20.0,value=2.0,step=0.1)
        sulfurdioxide=st.number_input("Total sulfur dioxide",min_value=0.0,max_value=300.0,value=100.0,step=1.0)
        density=st.slider("Density",min_value=0.9,max_value=1.1,value=0.995,step=0.001)
        alcohol=st.number_input("Alcohol",min_value=0.0,max_value=15.0,value=10.0,step=0.1)

    submit=st.form_submit_button("Submit")


if submit:
    data=pd.DataFrame([{
        'fixed acidity':fixed,
        'volatile acidity':volatile,
        'citric acid':citric,
        'residual sugar':residual,
        'chlorides':chlorides,
        'free sulfur dioxide':freesulfur,
        'total sulfur dioxide':sulfurdioxide,
        'density':density,
        'pH':ph,
        'sulphates':sulphates,
        'alcohol':alcohol
    }])
    prediction=model.predict(data)[0]

    if prediction==1:
        st.success("Good quality wine")
    else:
        st.warning("Bad quality wine")

