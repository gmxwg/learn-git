import streamlit as st
import requests

# 后端接口地址（固定，和FastAPI运行地址一致）
API_URL = "http://127.0.0.1:8000"

# 页面标题
st.title("🦸 英雄管理系统")

"""
你可以通俗地理解为：
这就是 “远程调用后端的函数”！
{API_URL}/heroes/
= 函数的地址（函数名）
json=data
= 传给函数的参数
后端的 @app.post (...) 函数
= 真正被调用的函数
return hero
= 函数的返回值
"""
# 1. 表单：创建英雄
st.subheader("添加新英雄")
with st.form("hero_form"):
    name = st.text_input("英雄姓名")
    age = st.number_input("年龄", min_value=0, max_value=100, value=20)
    power = st.text_input("能力（如：飞行、隐身）")
    submitted = st.form_submit_button("提交创建")

    # 提交后调用后端创建接口
    if submitted:
        if not name or not power:
            st.warning("姓名和能力不能为空！")
        else:
            data = {"name": name, "age": age, "power": power}
            response = requests.post(f"{API_URL}/heroes/", json=data)
            if response.status_code == 200:
                st.success(f"英雄「{name}」创建成功！")
            else:
                st.error("创建失败！")

# 2. 展示所有英雄
st.subheader("所有英雄列表")
response = requests.get(f"{API_URL}/heroes/")
if response.status_code == 200:
    heroes = response.json()
    if not heroes:
        st.info("暂无英雄数据")
    else:
        # 遍历英雄，展示信息+删除按钮
        for hero in heroes:
            col1, col2, col3, col4 = st.columns([1, 2, 2, 1])
            with col1:
                st.write(f"ID: {hero['id']}")
            with col2:
                st.write(f"姓名: {hero['name']}")
            with col3:
                st.write(f"能力: {hero['power']}")
            with col4:
                # 删除按钮：点击调用后端删除接口
                if st.button("删除", key=f"del_{hero['id']}"):
                    del_response = requests.delete(f"{API_URL}/heroes/{hero['id']}")
                    if del_response.status_code == 200:
                        st.success("删除成功！刷新页面即可更新")
                    else:
                        st.error("删除失败！")
else:
    st.error("获取英雄列表失败！")