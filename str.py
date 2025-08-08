import streamlit as st 
import requests
img_byt=None
st.title("🗑 Waste Management🚮♻")
cam=st.camera_input("Capture an image")

if cam:
    img_byt=cam.getvalue()
    st.image(img_byt,caption="Imagee..!!")

if img_byt:
    dic = {"file": ("image.jpg", img_byt, "image/jpeg")}
    res=requests.post("http://127.0.0.1:8000/predict",files=dic)
    response=res.json()
    st.write(response["Predicited_type"])