import streamlit as st 
import requests

class PrayerTimes :
    def timing(self,city):
        response = requests.get(f"https://api.aladhan.com/v1/timingsByAddress/09-21-2025?address={city},Pakistan&method=8")
        if response.status_code == 200 : 
            timings = response.json()["data"]["timings"]
            for prayer,time in timings.items():
                 st.markdown(f"""
                <div style="background:#f0f8ff; padding:10px; margin:5px; border-radius:10px; font-size:18px;">
                    <b>{prayer}:</b> {time}
                </div>
                """, unsafe_allow_html=True)
                # st.write(f"{prayer} : {time}")


obj = PrayerTimes()
st.title("Prayer times 🕙")
city=st.text_input( 'enter city')   
if st.button('check prayer time'):
    obj.timing(city)