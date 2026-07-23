import streamlit as st
import pickle
import numpy as np
import os


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="MediPredict AI",
    page_icon="🩺",
    layout="wide"
)


# -----------------------------
# Paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR,"model","model.pkl")
symptoms_path = os.path.join(BASE_DIR,"model","symptoms.pkl")
classes_path = os.path.join(BASE_DIR,"model","classes.pkl")



# -----------------------------
# Load Model Files
# -----------------------------

@st.cache_resource
def load_files():

    with open(model_path,"rb") as f:
        model = pickle.load(f)

    with open(symptoms_path,"rb") as f:
        symptoms = pickle.load(f)

    with open(classes_path,"rb") as f:
        diseases = pickle.load(f)

    return model,symptoms,diseases



model,symptoms,diseases = load_files()



# -----------------------------
# Disease Information Database
# -----------------------------

disease_info = {

"Fungal infection":{
"description":"A fungal infection occurs when fungi grow on or inside the body.",
"precautions":"Maintain hygiene, keep skin dry, and avoid sharing personal items.",
"diet":"Eat a balanced diet with fruits, vegetables and protein.",
"medicine":"Antifungal medicines should be taken only with medical advice.",
"specialist":"Dermatologist"
},


"Allergy":{
"description":"An allergy is an immune response to normally harmless substances.",
"precautions":"Avoid allergens and maintain a clean environment.",
"diet":"Stay hydrated and eat fresh healthy foods.",
"medicine":"Antihistamines may help after professional guidance.",
"specialist":"Allergist / Immunologist"
},


"Diabetes":{
"description":"Diabetes affects the body's blood sugar regulation.",
"precautions":"Exercise regularly and monitor blood sugar levels.",
"diet":"Prefer fiber-rich foods and reduce excess sugar.",
"medicine":"Diabetes medication requires doctor supervision.",
"specialist":"Endocrinologist"
},


"Hypertension":{
"description":"Hypertension means consistently high blood pressure.",
"precautions":"Reduce salt intake and maintain healthy lifestyle.",
"diet":"Eat vegetables, fruits and low-sodium foods.",
"medicine":"Blood pressure medicines require medical guidance.",
"specialist":"Cardiologist"
}

}



# -----------------------------
# CSS
# -----------------------------

st.markdown("""

<style>

.block-container{
padding-top:2rem;
}


.hero{

background:linear-gradient(
135deg,
#0f2027,
#203a43,
#2c5364
);

padding:45px;
border-radius:25px;
text-align:center;
color:white;

}


.hero h1{

font-size:55px;

}


.dashboard-card{

background:#171F2B;

padding:25px;

border-radius:20px;

text-align:center;

border:1px solid #30363d;

}


.number{

font-size:40px;
font-weight:bold;
color:#00E5A8;

}


.title{

color:white;
font-size:18px;

}


.main-card{

background:#171F2B;

padding:30px;

border-radius:25px;

border:1px solid #30363d;

}


.result-box{

background:#12372A;

padding:25px;

border-radius:20px;

border-left:8px solid #00E676;

color:white;

}


.stButton button{

background:linear-gradient(
90deg,
#00c6ff,
#0072ff
);

color:white;

height:50px;

border-radius:15px;

font-weight:bold;

}


</style>

""",unsafe_allow_html=True)



# -----------------------------
# Hero Section
# -----------------------------

st.markdown("""

<div class="hero">

<h1>🩺 MediPredict AI</h1>

<h3>
Machine Learning Disease Prediction System
</h3>

<p>
Predict possible diseases using symptoms
</p>

</div>

""",unsafe_allow_html=True)



st.write("")



# -----------------------------
# Dashboard Cards
# -----------------------------

c1,c2,c3 = st.columns(3)


with c1:

    st.markdown(f"""

<div class="dashboard-card">

<div style="font-size:45px">🦠</div>

<div class="number">
{len(diseases)}
</div>

<div class="title">
Diseases Supported
</div>

</div>

""",unsafe_allow_html=True)



with c2:

    st.markdown(f"""

<div class="dashboard-card">

<div style="font-size:45px">🧬</div>

<div class="number">
{len(symptoms)}
</div>

<div class="title">
Symptoms Available
</div>

</div>

""",unsafe_allow_html=True)



with c3:

    st.markdown("""

<div class="dashboard-card">

<div style="font-size:45px">🤖</div>

<div class="number">
AI
</div>

<div class="title">
Random Forest Model
</div>

</div>

""",unsafe_allow_html=True)


st.write("")
# -----------------------------
# Main Prediction Section
# -----------------------------

left,right = st.columns([1.2,1])


with left:

    st.markdown(
        '<div class="main-card">',
        unsafe_allow_html=True
    )

    st.subheader("🧬 Select Symptoms")


    selected_symptoms = st.multiselect(
        "Search and select symptoms",
        symptoms,
        placeholder="Type symptoms..."
    )


    st.write("")


    predict = st.button(
        "🔍 Predict Disease",
        use_container_width=True
    )


    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )



with right:

    st.markdown(
        '<div class="main-card">',
        unsafe_allow_html=True
    )


    st.subheader("🩺 Prediction Result")


    if predict:


        if len(selected_symptoms)==0:

            st.warning(
                "Please select symptoms first."
            )


        else:

            input_data = np.zeros(len(symptoms))


            for symptom in selected_symptoms:

                index = symptoms.index(symptom)

                input_data[index] = 1



            try:

                prediction = model.predict(
                    [input_data]
                )


                disease = diseases[prediction[0]]



                st.markdown(f"""

<div class="result-box">

<h1>
{disease}
</h1>

<hr>

<b>Status:</b>
Prediction Completed ✅

<br><br>

<b>Symptoms Selected:</b>
{len(selected_symptoms)}

<br><br>

<b>Model:</b>
Random Forest Classifier

</div>

""",
unsafe_allow_html=True)



                # Confidence Score

                if hasattr(model,"predict_proba"):

                    probability = model.predict_proba(
                        [input_data]
                    )

                    confidence = np.max(probability)*100


                    st.metric(
                        "🎯 Confidence Score",
                        f"{confidence:.2f}%"
                    )



                st.success(
                    "Please consult a healthcare professional for confirmation."
                )



                # -----------------------------
                # Disease Information
                # -----------------------------

                if disease in disease_info:


                    st.write("")

                    st.subheader(
                        "📋 Disease Information"
                    )


                    details = disease_info[disease]


                    a,b = st.columns(2)



                    with a:

                        st.info(
                            "🦠 Description\n\n"
                            + details["description"]
                        )


                        st.warning(
                            "⚠️ Precautions\n\n"
                            + details["precautions"]
                        )



                    with b:

                        st.success(
                            "🥗 Diet\n\n"
                            + details["diet"]
                        )


                        st.markdown(
                            "💊 **Medicine Information**\n\n"
                            + details["medicine"]
                        )


                        st.markdown(
                            "👨‍⚕️ **Recommended Specialist:** "
                            + details["specialist"]
                        )



            except Exception as e:

                st.error(
                    f"Prediction Error: {e}"
                )



    else:

        st.info(
            "Select symptoms and click Predict Disease."
        )



    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )



# -----------------------------
# About Section
# -----------------------------

st.write("")

st.markdown("---")


st.subheader(
    "📋 About MediPredict"
)


x,y,z = st.columns(3)


with x:

    st.markdown("""
### 🤖 AI Technology

Uses Machine Learning
to analyse symptom patterns.
""")


with y:

    st.markdown("""
### 🩺 Healthcare Support

Provides possible disease
prediction assistance.
""")


with z:

    st.markdown("""
### 🔒 Safe Usage

Educational project
for healthcare assistance.
""")



# -----------------------------
# Footer
# -----------------------------

st.markdown("""

<br>

<div style="
text-align:center;
color:#9ca3af;
">

© 2026 MediPredict AI |
Machine Learning Healthcare Project

</div>

""",
unsafe_allow_html=True)