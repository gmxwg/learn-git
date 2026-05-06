import streamlit as st

number = st.text_input("请输入你的账号")
pwd = st.text_input("请输入你的密码",type="password")

data = {"number":number,"pwd":pwd}

clicked = st.button("登录")

if(clicked):
    st.switch_page("front.py")