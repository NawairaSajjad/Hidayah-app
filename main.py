import streamlit as st

st.title("Quran O Hadith App")
st.set_page_config("Quran O Hadith", page_icon="🕋")
st.markdown("""
    <style>
    div.stButton > button[kind="primary"] {
        background-color: #F59E0B; /* Blue */
        color: white;
        width: 300px;   /* Wider than text */
        height: 50px;   /* Taller */
        border-radius: 10px;
        border : 2px solid #F59E0B;
        font-size: 18px;
        font-weight: bold;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #104E8B; /* Dark blue on hover */
        color: white;
    }
    </style>
""", unsafe_allow_html=True)
col1, col2 =st.columns([3,2])

with col1:
 if st.button("Mushaf", type="primary"):
    st.success("Mushaf button clicked!")
    st.switch_page("pages/Surah.py")
 if st.button("Hadith",type= "primary"):
    st.switch_page("pages/Hadith.py")
 if st.button("Prayer Times",type= "primary") :
    st.switch_page("pages/PrayerTimes.py")
 st.write(
    """
    📌 App Features

- **Recite the Holy Quran**  
  - Select any Surah from the list  
  - Read its translation  
  - Listen to its recitation by clicking on the **Mushaf** option  

- **Explore Hadiths**  
  - Access Hadiths from the six most popular collections  
  - Browse chapters and read individual Hadiths  

- **Check Prayer Times**  
  - View accurate daily prayer timings with just one click
    """
 )

with col2:
     st.image("images/logo.jpg")