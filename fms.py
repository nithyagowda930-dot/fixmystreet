# pip install streamlit-js-eval
import streamlit as st
from streamlit_js_eval import get_geolocation

st.title("FixMyStreet")

if "complaints" not in st.session_state:
    st.session_state.complaints = []

name = st.text_input("Your Name *")
issue = st.selectbox("Issue", ["Pothole", "Garbage", "Street Light", "Water Leakage", "Other"])
address = st.text_area("Address *")
description = st.text_area("Description *")

st.write("GPS Location * - Allow location permission")
gps = get_geolocation()

lat = None
lon = None
if gps and "coords"in gps:
    lat = gps["coords"]["latitude"]
    lon = gps["coords"]["longitude"]
    st.success(f"Location: {lat}, {lon}")

photo = st.file_uploader("Upload Photo *", type=["jpg", "jpeg", "png"])
if photo:
    st.image(photo, width=250)

if st.button("Submit"):
    if name == "" or address == "" or description == "":
        st.error("Fill all details")
    elif lat is None:
        st.error("GPS location is mandatory")
    elif photo is None:
        st.error("Photo is mandatory")
    else:
        st.session_state.complaints.append([name, issue, address, description, lat, lon, photo])
        st.success("Complaint Submitted")

st.header("All Complaints")
for c in st.session_state.complaints:
    st.write("Name:", c[0])
    st.write("Issue:", c[1])
    st.write("Address:", c[2])
    st.write("Description:", c[3])
    st.write("GPS:", c[4], c[5])
    st.image(c[6], width=250)
    st.write("---")
