import streamlit as st
import requests 

class ChapterDetail:
    
    def fetchChapterDetail(self,chapterNumber):
        response = requests.get(f"https://hadithapi.com/api/hadiths?apiKey=$2y$10$uUXLSww3EbKebq1cljtoOuXYgwhabHvoXBewf410XDyhDuqXQj1su&book=sahih-bukhari&chapter={chapterNumber}")
        if response.status_code == 200 :
            details = response.json()["hadiths"]["data"]
            st.subheader("hadiths")
            for i in details :
                st.subheader(f"hadith :{i["hadithNumber"]}\n",)
                st.write(i["hadithArabic"] )
                st.write(f"English translation :",i["hadithEnglish"])
                st.write(f"Urdu translation :",i["hadithUrdu"])
                
obj = ChapterDetail()
if "chapterNumber" in st.session_state:
    obj.fetchChapterDetail(st.session_state["chapterNumber"])
else:
    st.warning("Please select a Hadith Book first from the home page.")            