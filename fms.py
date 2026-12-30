# pip install streamlit-js-eval
import streamlit as st
from streamlit_js_eval import get_geolocation
import requests, base64
URL="https://sfaaffqelxiotueaqgyq.supabase.co/rest/v1/complaints"
KEY="sb_publishable_yBmKeYsvItVU2gLFZDeIwQ_UD5YfaGr"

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
        photo.seek(0); p=base64.b64encode(photo.read()).decode()
        requests.post(URL,headers={"apikey":KEY,"Authorization":"Bearer "+KEY},json={"name":name,"issue":issue,"address":address,"description":description,"lat":lat,"lon":lon,"photo":p})
        st.success("Complaint Submitted")        
st.header("All Complaints")
data=requests.get(URL,headers={"apikey":KEY,"Authorization":"Bearer "+KEY}).json()
for c in data:
    st.write("Name:", c["name"])
    st.write("Issue:", c["issue"])
    st.write("Address:", c["address"])
    st.write("Description:", c["description"])
    st.write("GPS:", c["lat"], c["lon"])
    st.image(base64.b64decode(c["photo"]), width=250)
    st.write("---")
