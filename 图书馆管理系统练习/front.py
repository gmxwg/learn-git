import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

if "logined" not in st.session_state:
    name = st.text_input("请输入账号")
    pwd = st.text_input("请输入密码",type="password")
    _,_,login = st.columns([4,4,1])
    with login:
        clicked = st.button("登录")
    if clicked:
        if name == "admin" and pwd == "123456":
            st.session_state["logined"] = True
            st.rerun()
        else:
            st.error("账号/密码错误")
else:
    with st.sidebar:
        st.title("📚 功能菜单")
        menu = st.radio(
            "请选择功能",
            ["添加新图书", "查看所有图书", "更新图书", "删除图书"]
        )
    if menu == "添加新图书":
        st.subheader("添加新图书")
        with st.form("book_form"):
            title = st.text_input("图书标题")
            author = st.text_input("图书作者")
            price = st.number_input("图书价格",value = 10.0, min_value = 0.0,max_value = 100.0)
            is_available = st.selectbox("是否可购买",["可以","不可以"])
            if is_available == "可以":
                available = True
            else:
                available = False

            submitted = st.form_submit_button("添加图书")
            if submitted:
                if not title or not author:
                    st.warning("书名与作者不能为空")
                else:
                    data = {
                        "title":title,
                        "author":author,
                        "price":price,
                        "is_available":available,
                    }
                add_key = f"{API_URL}/root/add_book"
                response = requests.post(add_key,json=data)
                if response.status_code == 201:
                    st.subheader(f"书本[{title}]添加成功！")
                else:
                    st.error("创建失败")


    if menu == "查看所有图书":
        st.subheader("查看所有图书")
        with st.form("get_book"):
            submitted = st.form_submit_button("查询所有图书")
            if submitted:
                get_key = f"{API_URL}/root/get_books"
                response = requests.get(get_key)
                if response.status_code != 200:
                    st.subheader(f"书本查询失败！")
                else:
                    books = response.json()
                    pd = pd.DataFrame(books)
                    st.dataframe(pd)

        st.subheader("查询图书")
        with st.form("get_id_book"):
            id = st.number_input("输入书本id",value=0)
            submitted = st.form_submit_button("查询图书")
            if submitted:
                get_id_key = f"{API_URL}/root/get_books/{str(id)}"
                response = requests.get(get_id_key)
                if response.status_code != 200:
                    st.subheader(f"书本id：{id}查询失败！")
                else:
                    pd = pd.DataFrame([response.json()])
                    st.write(pd)


    if menu == "更新图书":
        st.subheader("更新图书")
        with st.form("book_update"):
            id = st.number_input("输入书本id", value=0)
            title = st.text_input("图书标题")
            author = st.text_input("图书作者")
            price = st.number_input("图书价格",value = 10.0, min_value = 0.0,max_value = 100.0)
            is_available = st.selectbox("是否可购买",["可以","不可以"])
            submitted = st.form_submit_button("更新图书")
            if submitted:
                update_id_key = f"{API_URL}/root/update_book/{str(id)}"
                json = {
                    "id":id,
                    "title":title,
                    "author":author,
                    "price":price,
                    "is_available":True if is_available == "可以" else False,
                }
                response = requests.put(update_id_key,json=json)
                if response.status_code == 200:
                    st.subheader(f"书本更新成功！")
                else:
                    st.error("更新失败")

    if menu == "删除图书":
        st.subheader("删除图书")
        with st.form("book_delete"):
            id = st.number_input("输入书本id", value=0)
            submitted = st.form_submit_button("删除图书")
            if submitted:
                update_id_key = f"{API_URL}/root/delete_book/{str(id)}"

                response = requests.delete(update_id_key)
                if response.status_code == 200:
                    st.subheader(f"书本删除成功！")
                else:
                    st.error("更新失败")