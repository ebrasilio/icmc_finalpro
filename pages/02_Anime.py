import requests
import streamlit as st
from streamlit_lottie import st_lottie

st.title("Animações do Lottie do Streamlit")

def load_anime(url: str):
    req = requests.get(url)
    if req.status_code != 200:
        return None
    return req.json()

url_anime = "https://lottie.host/7319fc5f-198f-4690-b72a-f73e5c43a739/NAXi1W015u.json"
anime_chat = load_anime(url_anime)
st_lottie(anime_chat, key="animaChat")
