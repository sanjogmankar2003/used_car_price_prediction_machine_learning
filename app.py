import streamlit as st
import pandas as pd
import pickle

# ----------------------------
# LOAD MODEL
# ----------------------------
model = pickle.load(open("car_price_model.pkl","rb"))

# ----------------------------
# PRICE FORMAT
# ----------------------------
def format_price(price):
    if price >= 10000000:
        return f"₹ {price/10000000:.2f} Cr"
    elif price >= 100000:
        return f"₹ {price/100000:.2f} Lakh"
    elif price >= 1000:
        return f"₹ {price/1000:.2f} K"
    else:
        return f"₹ {price}"

# ----------------------------
# INITIAL SESSION STATE
# ----------------------------
defaults = {
    "company":"",
    "car_name":"",
    "years":0,
    "owner":"First Owner",
    "state":"",
    "city":"",
    "prediction":None
}

for k,v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ----------------------------
# RESET FUNCTION
# ----------------------------
def reset_form():
    for k,v in defaults.items():
        st.session_state[k] = v

# ----------------------------
# PREDICT FUNCTION
# ----------------------------
def predict_price():

    data = pd.DataFrame({
        "name":[st.session_state.car_name],
        "company":[st.session_state.company],
        "years":[st.session_state.years],
        "city":[st.session_state.city],
        "state":[st.session_state.state],
        "owner":[st.session_state.owner],
        "fuel":["Petrol"]
    })

    prediction = model.predict(data)
    st.session_state.prediction = int(prediction[0])

# ----------------------------
# PAGE TITLE
# ----------------------------
st.title("🚗 CARZ4 SALE")
st.markdown("### Used Car Price Prediction using Machine Learning")
st.markdown("---")

# ----------------------------
# SIDEBAR INPUTS
# ----------------------------
st.sidebar.header("User Inputs")

st.sidebar.text_input("Car Company", key="company")
st.sidebar.text_input("Car Name", key="car_name")

st.sidebar.number_input(
    "Car Age (Years)",
    min_value=0,
    max_value=30,
    step=1,
    key="years"
)

st.sidebar.selectbox(
    "Car Owner",
    ["First Owner","Second Owner"],
    key="owner"
)

st.sidebar.text_input("State", key="state")
st.sidebar.text_input("City", key="city")

st.sidebar.markdown("---")

# BUTTONS ON LEFT
st.sidebar.button("🔍 Predict Car Price", on_click=predict_price)
st.sidebar.button("🔄 Refresh Form", on_click=reset_form)

# ----------------------------
# PAGE LAYOUT
# ----------------------------
col1, col2 = st.columns(2)

# ----------------------------
# USER SUMMARY
# ----------------------------
with col1:

    st.subheader("📋 User Summary")

    st.write("**Car Company:**", st.session_state.company)
    st.write("**Car Name:**", st.session_state.car_name)
    st.write("**Car Age:**", st.session_state.years)
    st.write("**Owner:**", st.session_state.owner)
    st.write("**State:**", st.session_state.state)
    st.write("**City:**", st.session_state.city)

# ----------------------------
# PREDICTION
# ----------------------------
with col2:

    st.subheader("💡 Prediction")

    if st.session_state.prediction:

        formatted_price = format_price(st.session_state.prediction)

        st.success(f"Estimated Price: {formatted_price}")

        st.markdown("---")

        st.subheader("🧾 Prediction Slip")

        slip = pd.DataFrame({
            "Car Company":[st.session_state.company],
            "Car Name":[st.session_state.car_name],
            "Car Age":[st.session_state.years],
            "Owner":[st.session_state.owner],
            "State":[st.session_state.state],
            "City":[st.session_state.city],
            "Estimated Price":[formatted_price]
        })

        st.table(slip)