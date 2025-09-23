import streamlit as st
import requests
# from playsound import playsound

class Surah:
    surahNum = 0
    select = ""
    def fetchSurah(self,surahNum):
     self.surahNum = surahNum
     response = requests.get(f"http://api.alquran.cloud/v1/surah/{self.surahNum}/ar.asad")
     if response.status_code ==200 :
         ayahList = response.json()["data"]["ayahs"]
         surahName =response.json()["data"]["name"]
         st.subheader(surahName)
         for i in ayahList :
             st.markdown(i["text"])

    def translation(self,surahNum,select):
        self.surahNum = surahNum
        self.select = select
        response = requests.get(f"http://api.alquran.cloud/v1/surah/{self.surahNum}/{self.select}")
        if response.status_code == 200 :
            ayahList = response.json()["data"]["ayahs"]
            for i in ayahList:
                st.write(i["text"])
    
    def selectLanguage(self):
       
        response = requests.get("http://api.alquran.cloud/v1/edition")
        if response.status_code == 200 :
            edition = []
            edition_map = {}
            details = response.json()["data"]
            for i in details :
                identification = f"{i["identifier"]} - {i["language"]}"
                edition.append(identification)
                edition_map[identification] = i["identifier"]
            select  =  st.selectbox("Select translation language",options=edition)
            if select :
              return edition_map[select]      
        return None   
    
    def recitation(self,surahNum):
        self.surahNum = surahNum
        response = requests.get(f"http://api.alquran.cloud/v1/surah/{self.surahNum}/ar.alafasy")
        if response.status_code == 200 :
                listen = response.json()["data"]["ayahs"]
                for i in listen :
                    st.audio(i["audio"])

st.title("Recite Surah")
num = st.number_input("enter surah number : ")
obj = Surah()

if st.button("Show surah") : 
    obj.fetchSurah(num)
selected_lang =obj.selectLanguage()    
st.subheader("Translation")    
if selected_lang :
 obj.translation(num,selected_lang)  

if st.button("listen Recitation")  :
    obj.recitation(num)










