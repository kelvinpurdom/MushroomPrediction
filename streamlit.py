# import packages
import streamlit as st
import pandas as pd
from prediction import predict
import webbrowser

# The label shown in the app -> the code used in the dataset
# (see raw_data/secondary_data_meta.txt)
COLORS = {
    'Brown': 'n', 'Yellow': 'y', 'White': 'w', 'Grey': 'g', 'Red': 'e', 'Orange': 'o',
    'Green': 'r', 'Purple': 'u', 'Pink': 'p', 'Black': 'k', 'Blue': 'l', 'Buff': 'b',
}
CAP_SURFACE = {
    'Sticky': 't', 'Smooth': 's', 'Scaly': 'y', 'Shiny': 'h', 'Grooves': 'g', 'Fleshy': 'e',
    'Silky': 'k', 'Fibrous': 'i', 'Wrinkled': 'w', 'Leathery': 'l',
}
CAP_SHAPE = {
    'Convex': 'x', 'Flat': 'f', 'Sunken': 's', 'Bell Shaped': 'b', 'Spherical': 'p',
    'Conical': 'c', 'Other': 'o',
}
# No mushroom in the dataset has blue gills
GILL_COLOR = {name: code for name, code in COLORS.items() if name != 'Blue'} | {'None': 'f'}
GILL_ATTACHMENT = {
    'Adnate': 'a', 'Descending': 'd', 'Adnexed': 'x', 'Notched': 's', 'Free': 'e',
    'Pores': 'p', 'None': 'f',
}
STEM_COLOR = COLORS | {'None': 'f'}
RING_TYPE = {
    'Evanescent': 'e', 'Flaring': 'r', 'Grooved': 'g', 'Large': 'l', 'Movable': 'm',
    'Pendant': 'p', 'Ring Zone': 'z', 'None': 'f',
}
HABITAT = {
    'Woods': 'd', 'Grasses': 'g', 'Leaves': 'l', 'Meadows': 'm', 'Heaths': 'h',
    'Paths': 'p', 'Waste': 'w', 'Urban': 'u',
}
SEASON = {'Spring': 's', 'Summer': 'u', 'Autumn': 'a', 'Winter': 'w'}
YES_NO = {'False': 'f', 'True': 't'}

# set tab button
st.set_page_config(page_title='Mushroom Prediction')

# remove menu and footer from streamlit
hide_default_format = """
       <style>

       footer {visibility: hidden;}
       </style>
       """
st.markdown(hide_default_format, unsafe_allow_html=True)

# Set the title of the page
st.title('The Poisonous Mushroom Predictor')
st.subheader('Created by Kelvin Purdom')
st.markdown("""Using the Random Forest Classifier
            and preprocessing tools, I have built
            a Machine Learning Model that can predict
            with 99.9% accuracy, if a mushroom is
            poisonous using these variables below. Try it out!""")

url = 'https://github.com/kelvinpurdom'
if st.button('Kelvins Github'):
    webbrowser.open_new_tab(url)
st.image("""https://www.wissenschaft.de/wp-content/uploads/2/2/22-04-12-depression.jpg""")
st.markdown('Photo: Shutterstock')
st.subheader("Enter the Characteristics of the Mushroom:")

# Create three columns on the page
col1, col2, col3 = st.columns(3)

with col1:
    cap_diameter = st.number_input('Cap-diameter(cm):', min_value=0.0, max_value=64.0, value=1.0, step= 1.0)
    cap_surface = st.selectbox('Cap Surface:', list(CAP_SURFACE))
    cap_color = st.selectbox('Cap Colour:', list(COLORS))
    does_bruise_or_bleed = st.selectbox('Does Bruise or Bleed:', list(YES_NO))
    cap_shape = st.selectbox('Cap Shape:', list(CAP_SHAPE))
    st.image("""https://i0.wp.com/midwestmycology.org/wp-content/uploads/2019/06/mushroom-cap-shapes.jpg?fit=900%2C178&ssl=1""")
with col2:

    st.markdown('')
    gill_color = st.selectbox('Gill Colour:', list(GILL_COLOR))
    st.markdown('')
    stem_height = st.number_input('Stem Height(cm):', min_value=0.0, max_value=34.0, value=1.0,step= 1.0)
    st.markdown('')
    stem_width = st.number_input('Stem Width(mm):', min_value=0.0, max_value=104.0, value=10.0,step= 1.0)
    st.markdown('')
    gill_attachment = st.selectbox('Gill Attachment:', list(GILL_ATTACHMENT))
    st.markdown('')
    st.markdown('')
    st.image("""https://biolwww.usask.ca/fungi/graphics/glossary_pictures/glossary_pic19""")
with col3:

    stem_color = st.selectbox('Stem Colour:', list(STEM_COLOR))
    has_ring = st.selectbox('Has a Ring:', list(YES_NO))
    habitat = st.selectbox('Habitat:', list(HABITAT))
    season = st.selectbox('Season:', list(SEASON))
    ring_type = st.selectbox('Ring Type:', list(RING_TYPE))
    st.image("""https://datascienceplus.com/wp-content/uploads/2018/02/mushroom-ring-type.jpg""")

# streamlit button to activate predict function
if st.button('Is This Mushroom Poisonous? '):
    result = predict(pd.DataFrame([{
        'cap-diameter': cap_diameter,
        'cap-shape': CAP_SHAPE[cap_shape],
        'cap-surface': CAP_SURFACE[cap_surface],
        'cap-color': COLORS[cap_color],
        'does-bruise-or-bleed': YES_NO[does_bruise_or_bleed],
        'gill-attachment': GILL_ATTACHMENT[gill_attachment],
        'gill-color': GILL_COLOR[gill_color],
        'stem-height': stem_height,
        'stem-width': stem_width,
        'stem-color': STEM_COLOR[stem_color],
        'has-ring': YES_NO[has_ring],
        'ring-type': RING_TYPE[ring_type],
        'habitat': HABITAT[habitat],
        'season': SEASON[season],
    }]))

    if result[0] == 'p':
        # if Mushroom is predicted as poisonous
        st.header('YES, Be Careful, I am very, very, very sure that this Mushroom contains Poison')
        st.image("""https://www.udiscovermusic.com/wp-content/uploads/2020/10/Poison-GettyImages-1189389370.jpg""")
        st.markdown('Photo: Ross Marino/Getty Images')

    elif result[0] == 'e':
        # if Mushroom is predicted as not poisonous
        st.header('The model predicts this mushroom is not poisonous')
        st.warning('Never eat a wild mushroom based on this app. It was trained on simulated data and can be wrong.')
        st.image("""https://www.udiscovermusic.com/wp-content/uploads/2020/11/Mo%CC%88tley-Cru%CC%88e-GettyImages-1202277301.jpg""")
        st.markdown('Photo: Ross Marino/Getty Images')
