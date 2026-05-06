import time

import requests
import streamlit as st
import pandas as pd

API_URL = "http://127.0.0.1:8000"

# 这是后续备注，表面这是我对该项目的更新
if "logined" not in st.session_state:
    tab1,tab2 = st.tabs(["登录","注册"])
    with tab1:
        username = st.text_input("请输入账号",key = "登录")
        password = st.text_input("请输入密码",type="password",key = "登录密码")
        _,_,cl = st.columns([4,4,1])
        with cl:
            clicked = st.button("登录")
        if clicked:
            login_url = f"{API_URL}/root/login"
            data = {"username": username,"password":password}
            response = requests.post(login_url,json=data)
            if response.status_code != 200:
                st.error("登陆失败")
            else:
                st.session_state["logined"] = True
                st.rerun()
    with tab2:
        username = st.text_input("请输入账号",key = "注册")
        password = st.text_input("请输入密码", type="password",key = "注册密码")
        _, _, cl2 = st.columns([4, 4, 1])
        with cl2:
            clicked2 = st.button("注册")
        if clicked2:
            register_url = f"{API_URL}/root/register"
            data = {"username": username, "password": password}
            response = requests.post(register_url, json=data)
            if response.status_code != 200:
                st.error("注册失败")
            else:
                st.success("注册成功，请返回登录")
else:
    st.title("图书管理系统")
    with st.sidebar:
        menu = st.radio("选择功能",["添加图书","浏览图书","更新图书","删除图书"])
    if menu == "添加图书":
        title = st.text_input("输入图书名称")
        author = st.text_input("输入作者")
        price = st.number_input("输入价格",value=0.0,step = 0.5)
        _,_,cl = st.columns([4,4,1])
        with cl:
            clicked = st.button("添加")
            if clicked:
                add_key = f"{API_URL}/root/add_book"
                data = {"title":title,"author":author,"price":price}
                response = requests.post(add_key,json=data)
                if response.status_code != 200:
                    st.error("添加失败")
                else:
                    st.success("添加成功")
    elif menu == "浏览图书":
        browser_key = f"{API_URL}/root/get_all_books"
        response = requests.get(browser_key)
        if response.status_code != 200:
            st.error("查询失败")
        else:
            books = response.json()
            df = pd.DataFrame(books)
            st.dataframe(df)

    elif menu == "更新图书":
        id = st.number_input("输入书本id",value=0)
        title = st.text_input("输入图书名称")
        author = st.text_input("输入作者")
        price = st.number_input("输入价格", value=0.0, step=0.5)
        _,_,cl = st.columns([4,4,1])
        with cl:
            clicked = st.button("确认修改")
            if clicked:
                update_key = f"{API_URL}/root/update/{id}"
                data = {"id":id,"title":title,"author":author,"price":price}
                response = requests.put(update_key,json=data)
                if response.status_code != 200:
                    st.error("修改失败")
                else:
                    st.success("修改成功")

    elif menu == "删除图书":
        if "query" not in st.session_state:
            st.session_state["query"] = False
        id = st.number_input("输入删除书本id",value = 0)
        query_key = f"{API_URL}/root/query/{id}"
        _,_,cl1 = st.columns([4,4,1])
        with cl1:
            clicked1 = st.button("查询")
        if clicked1:
            st.session_state["query"] = True
        if st.session_state["query"] == True:
            response = requests.get(query_key)
            df = pd.DataFrame([response.json()])
            st.dataframe(df)
            _,_,cl = st.columns([10,0.5,2])
            with cl:
                clicked = st.button("确认删除")
                if clicked:
                    delete_key = f"{API_URL}/root/delete/{id}"
                    response = requests.delete(delete_key)
                    if response.status_code != 200:
                        st.error("删除失败")
                    else:
                        st.success("删除成功")
                    st.session_state["query"] = False
                    time.sleep(0.5)
                    st.rerun()
