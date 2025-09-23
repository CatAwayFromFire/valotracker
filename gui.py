import pandas as pd
import streamlit as st
import numpy as np
from app import User

def profile(name,tag):
    user = User(name,tag)
    user.getUserData()
    return user



st.text_input("Username",key="username")
st.text_input("Tag",key="tag")

if st.button("search"):
    user = profile(st.session_state.username,st.session_state.tag)
    st.write(user.name,"  #",user.tag)

    st.image(user.profileInfo['card']['small'])

    user.getMatchlist()
    kd = user.KD()

    st.badge(f"KD: {round(kd["kd"],2)}")

    df = pd.DataFrame({'Kills':kd["kills"], 'Deaths':kd["deaths"]})

    st.write("Player that you've played the most:  ")
    st.badge(user.friends())



    st.line_chart(df)




