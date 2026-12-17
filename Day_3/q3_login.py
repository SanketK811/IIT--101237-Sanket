
import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Create CSV files
if not os.path.exists("users.csv"):
    pd.DataFrame(columns=["userid", "username", "password"]).to_csv("users.csv", index=False)

if not os.path.exists("userfiles.csv"):
    pd.DataFrame(columns=["userid", "filename", "datetime"]).to_csv("userfiles.csv", index=False)

users = pd.read_csv("users.csv")

# Session
if "login" not in st.session_state:
    st.session_state.login = False
    st.session_state.userid = None

# Sidebar Menu
if st.session_state.login:
    menu = st.sidebar.radio("Menu", ["Explore CSV", "See History", "Logout"])
else:
    menu = st.sidebar.radio("Menu", ["Home", "Login", "Register"])

st.title("CSV Explorer")

# Home
if menu == "Home":
    st.write("Welcome! Please Login or Register.")

# Register
elif menu == "Register":
    name = st.text_input("Username").strip()
    pwd = st.text_input("Password", type="password").strip()

    if st.button("Register"):
        users = pd.read_csv("users.csv")
        users["username"] = users["username"].astype(str).str.strip()

        if name == "" or pwd == "":
            st.error("Enter all details")
        elif name in users["username"].values:
            st.error("Username already exists")
        else:
            uid = int(users["userid"].max()) + 1 if not users.empty else 1
            users.loc[len(users)] = [uid, name, pwd]
            users.to_csv("users.csv", index=False)
            st.success("Registration Successful")

# Login
elif menu == "Login":
    name = st.text_input("Username").strip()
    pwd = st.text_input("Password", type="password").strip()

    if st.button("Login"):
        users = pd.read_csv("users.csv")
        users["username"] = users["username"].astype(str).str.strip()
        users["password"] = users["password"].astype(str).str.strip()

        user = users[(users.username == name) & (users.password == pwd)]

        if not user.empty:
            st.session_state.login = True
            st.session_state.userid = int(user.iloc[0]["userid"])
            st.rerun()
        else:
            st.error("Invalid Username or Password")

# Explore CSV
elif menu == "Explore CSV":
    file = st.file_uploader("Upload CSV", type=["csv"])

    if file and st.button("Upload"):
        df = pd.read_csv(file)
        st.dataframe(df)

        h = pd.read_csv("userfiles.csv")
        h.loc[len(h)] = [st.session_state.userid, file.name, datetime.now()]
        h.to_csv("userfiles.csv", index=False)
        st.success("File Uploaded Successfully")

# History
elif menu == "See History":
    h = pd.read_csv("userfiles.csv")
    st.dataframe(h[h.userid == st.session_state.userid])

# Logout
elif menu == "Logout":
    st.session_state.login = False
    st.session_state.userid = None
    st.success("Thank You!")
    st.rerun()
