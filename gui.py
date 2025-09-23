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
    print(st.session_state.username)
    print(st.session_state.tag)
    user = profile(st.session_state.username,st.session_state.tag)
    st.write(user.name,"  #",user.tag)
    user.getMatchlist()
    kd = user.KD()
    st.image(user.profileInfo['card']['small'])

    st.badge(f"KD: {round(kd["kd"],2)}")

    print(kd)
    df = pd.DataFrame({'Kills':kd["kills"], 'Deaths':kd["deaths"]})
    print(df)

    st.line_chart(df)




