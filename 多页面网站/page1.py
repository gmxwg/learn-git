import streamlit as st
import pandas as pd

st.title("My first app")
st.write("### 早上好！！！")

a = 329 * 3 # 会自动调用write
a

[11, 22, 33]

{"a":"1","b":"2","c":"3"}

# st.image("sjzxd.png", width=300)

df = pd.DataFrame({"学号":["01","02","03"],
              "班级":["二班","一班","二班"],
              "成绩":["92","67","70"]})

st.dataframe(df) # 交互式表格

st.divider() # 分割线

st.table(df) # 静态表格