import streamlit as st

gender = st.radio("你的性别是什么？",
         ["男性","女性","不透露"],
         index = None)

if gender:
    st.write(f"你选择的性别是{gender}")

st.divider()
contact = st.selectbox("你希望通过什么方式联系？",
             ["电话","邮件","微信","QQ","其他"])
st.write(f"好的，我们会通过{contact}联系")

st.divider()

choose = st.multiselect("你希望通过什么方式联系？",
             ["电话","邮件","微信","QQ","其他"])

for c in choose:
    st.write(f"你期望的联系方式是{c}")

st.divider()

height = st.slider("你的身高是多少厘米？",value = 170,min_value = 100,max_value = 170,step = 1)
st.write(f"你的身高是{height}厘米")

st.divider()

upload_file = st.file_uploader("上传文件",type = ["png","jpg","jpeg"])

if upload_file:
    st.write(f"你上传的文件是{upload_file.name}")
    st.write(f"文件内容如下{upload_file.read()}")