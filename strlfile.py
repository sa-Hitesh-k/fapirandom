import streamlit as st
import requests

url = "http://127.0.0.1:8000/filter-plans-by-subscriptions"
query_params = {
    "q" :['BGMI']
}

response = requests.get(url, params=query_params)
st.write(response.json())

    