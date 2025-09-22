import requests
import streamlit as st
class Chapters:
    
     def fetchChapter(self,bookSlug):
         response = requests.get(f"https://hadithapi.com/api/{bookSlug}/chapters?apiKey=$2y$10$uUXLSww3EbKebq1cljtoOuXYgwhabHvoXBewf410XDyhDuqXQj1su")
         if response.status_code == 200 :
             chapters = response.json()["chapters"]
             for i in chapters:
           
              if   st.button(f"{i["chapterNumber"]}: {i["chapterEnglish"]}"):
               st.session_state["chapterNumber"] = i["chapterNumber"]
               st.switch_page("pages/ChapterDetail.py")

obj = Chapters()

# obj.fetchChapter(bookSlug)
st.title("Chapters")


if "bookSlug" in st.session_state:
    obj.fetchChapter(st.session_state["bookSlug"])
else:
    st.warning("Please select a Hadith Book first from the home page.")