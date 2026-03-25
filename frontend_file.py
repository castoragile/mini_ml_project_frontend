import streamlit as st
import requests

# Title
st.title('this is an awesome front')
st.write('...which predicts the type of a flower')

# Sliders
sl = st.slider('Sepal length', 0, 4)
sw = st.slider('Sepal width', 0, 4)
pl = st.slider('Petal length', 0, 4)
pw = st.slider('Petal width', 0, 4)

# Query API
API_URL = 'https://my-dockerized-app-878520993785.europe-west1.run.app/predict'
query = API_URL \
    + '?sepal_length=' \
    + str(sl) \
    + '&sepal_width=' \
    + str(sw) \
    + '&petal_length=' \
    + str(pl) \
    + '&petal_width=' \
    + str(pw)

st.write(f'query URL: {query}')
response = requests.get(query)
prediction = response.json()["prediction"]
st.write(f'request status: {response.status_code}')
st.write(f'predicted flower class: {prediction}')
#GET /predict?sepal_length=1&sepal_width=0&petal_length=1&petal_width=1
