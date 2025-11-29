import streamlit as st
import pickle
import numpy as np
import base64

# लोकल इमेज को base64 में कन्वर्ट करने वाला फंक्शन
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# बैकग्राउंड इमेज सेट करने वाला फंक्शन
def set_background_local_image(image_file):
    bin_str = get_base64_of_bin_file(image_file)
    page_bg_img = f'''
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{bin_str}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

# लोकल jpg इमेज लगाओ (फोल्डर में irrigation.jpg होना चाहिए)
set_background_local_image('irrigation.jpg')

# मॉडल लोड करो
model = pickle.load(open('model.pkl', 'rb'))

# पेज सेटिंग
st.set_page_config(
    page_title="Irrigation Prediction 🌾",
    page_icon="💧",
    layout="centered"
)

# CSS स्टाइलिंग (कलर चेंज + container + हिंदी टेक्स्ट सफेद)
st.markdown(
    """
    <style>
    .main-container {
        background: rgba(255, 255, 255, 0.85);
        border-radius: 20px;
        padding: 40px 30px;
        max-width: 600px;
        margin: 50px auto 100px auto;
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #014f86;
    }
    h1 {
        font-weight: 900;
        font-size: 3rem;
        text-align: center;
        margin-bottom: 10px;
        color: #014f86;
        text-shadow: 2px 2px 5px #c9e6ff;
    }
    p.subtitle {
        text-align: center;
        font-size: 1.25rem;
        margin-bottom: 2rem;
        color: white !important;
        font-weight: 600;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.7);
    }
    .input-box {
        background: #f9fafb;
        border-radius: 15px;
        padding: 20px 25px;
        margin-bottom: 22px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .input-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(0,0,0,0.15);
    }
    label {
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        color: white !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.6);
        display: block;
        margin-bottom: 8px !important;
    }
    input[type="number"] {
        border: 2px solid #e76f51 !important;
        border-radius: 10px !important;
        padding: 10px 15px !important;
        font-size: 1.05rem !important;
        color: #264653 !important;
        width: 100% !important;
        box-sizing: border-box;
        transition: border-color 0.3s ease;
    }
    input[type="number"]:focus {
        border-color: #2a9d8f !important;
        outline: none !important;
        box-shadow: 0 0 8px #2a9d8f;
    }
    .stButton>button {
        background-color: #264653 !important;
        color: white !important;
        font-weight: 700 !important;
        font-size: 1.25rem !important;
        padding: 14px 40px !important;
        border-radius: 30px !important;
        margin-top: 10px !important;
        width: 100% !important;
        transition: background-color 0.3s ease;
        box-shadow: 0 5px 15px rgba(38, 70, 83, 0.6);
    }
    .stButton>button:hover {
        background-color: #2a9d8f !important;
        box-shadow: 0 8px 25px rgba(42, 157, 143, 0.8);
    }
    .result {
        margin-top: 25px;
        font-size: 1.5rem;
        font-weight: 700;
        color: #014f86;
        text-align: center;
        background: #d1e7ff;
        padding: 15px;
        border-radius: 15px;
        box-shadow: 0 4px 20px rgba(1,79,134,0.2);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# कंटेनर स्टार्ट
st.markdown('<div class="main-container">', unsafe_allow_html=True)

st.markdown("<h1>🌾 Irrigation Prediction App</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">नीचे दी गई जानकारी भरें ताकि हम सिंचाई की जरूरत का अनुमान लगा सकें।</p>', unsafe_allow_html=True)

# इनपुट फील्ड्स
with st.container():
    st.markdown('<div class="input-box">', unsafe_allow_html=True)
    temperature = st.number_input("🌡️ Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0, step=0.1)
    st.markdown('</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="input-box">', unsafe_allow_html=True)
    humidity = st.number_input("💧 Humidity (%)", min_value=0.0, max_value=100.0, value=50.0, step=0.1)
    st.markdown('</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="input-box">', unsafe_allow_html=True)
    rainfall = st.number_input("☔ Rainfall (mm)", min_value=0.0, max_value=500.0, value=20.0, step=0.1)
    st.markdown('</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="input-box">', unsafe_allow_html=True)
    soil_moisture = st.number_input("🌱 Soil Moisture (%)", min_value=0.0, max_value=100.0, value=30.0, step=0.1)
    st.markdown('</div>', unsafe_allow_html=True)

# Prediction के लिए फीचर्स बनाओ
input_features = np.array([[temperature, humidity, rainfall, soil_moisture]])

# Predict बटन और रिजल्ट दिखाओ
if st.button("Predict Irrigation Need 💧"):
    try:
        prediction = model.predict(input_features)
        irrigation_needed = prediction[0]
        st.markdown(f'<div class="result">💦 Estimated irrigation water needed: <strong>{irrigation_needed:.2f} units</strong></div>', unsafe_allow_html=True)
    except Exception as e:
        st.error(f"Prediction failed! Error: {e}")

st.markdown('</div>', unsafe_allow_html=True)
