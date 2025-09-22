import streamlit as st
import requests
class Hadith:
    
     def fetchHadithList(self):
         response = requests.get("https://hadithapi.com/api/books?apiKey=$2y$10$uUXLSww3EbKebq1cljtoOuXYgwhabHvoXBewf410XDyhDuqXQj1su")
         if response.status_code == 200 :
             bookList = response.json()["books"][:6]
             for i in bookList :
              if st.button(i["bookName"],type="primary"):
                   st.session_state["bookSlug"] = i["bookSlug"]
                    # go to chapters page
                   st.switch_page("pages/Chapters.py")

            #    bookSlug = i["bookSlug"]
            #    obj.fetchChapter(bookSlug)

st.markdown("""
    <style>
    div.stButton > button[kind="primary"] {
        background-color:  #F59E0B; /* Blue */
        color: white;
        width: 600px;   /* Wider than text */
        height: 50px;   /* Taller */
        border-radius: 10px;
        border : 2px solid  #F59E0B;
        font-size: 18px;
        font-weight: bold;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #104E8B; /* Dark blue on hover */
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

obj = Hadith()
st.title("Hadith Books")
obj.fetchHadithList()                 