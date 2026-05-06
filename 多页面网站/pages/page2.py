import streamlit as st

name = st.text_input("请输入你的名字: ")

if name:
    st.write(f"你好，{name}")

st.divider()

password = st.text_input("请输入你的密码:",type="password")

st.divider()

paragraph = st.text_area("请输入一段自我介绍: ")

st.divider()

age = st.number_input("请输入你的准确年龄: ",value = 20.0,step = 5.0)

age = st.number_input("请输入你的年龄: ",value = 20,min_value = 0, max_value = 100, step = 5)
st.divider()

checked = st.checkbox("我同意以上条款")
if checked:
    st.write("感谢你的同意! ")
    st.switch_page("pages/page3.py")
st.divider()

submitted = st.button("提交")
if submitted:
    st.write("提交成功!")

