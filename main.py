import streamlit as st
import pymysql

# Database connection function
def get_connection():
    return pymysql.connect(
        host='localhost',       # or '127.0.0.1'
        user='root',            # your MySQL username
        password='8983',            # your MySQL password (default empty for WAMP)
        database='manthanstudent'
    )

# Streamlit form
st.title("User Info Submission Form")

with st.form("user_form"):
    rgrade= st.text_input("grade")
    rname = st.text_input("name")
    submitted = st.form_submit_button("Submit")

    if submitted:
        if rgrade:
            try:
                connection = get_connection()
                cursor = connection.cursor()
                cursor.execute("INSERT INTO result (rgrade,rname) VALUES (%r,%r)", (rgrade,rname))
                connection.commit()
                st.success("Data submitted successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
            finally:
                cursor.close()
                connection.close()
        else:
            st.warning("Please fill in all fields.")
