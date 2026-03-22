from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# -------------------------------
# Clean SQL Response
# -------------------------------
def clean_sql_response(response):
    response = response.strip()
    response = response.replace("```sql", "").replace("```", "")
    return response

# -------------------------------
# Gemini Response Function
# -------------------------------
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    response = model.generate_content([prompt[0], question])
    sql = clean_sql_response(response.text)
    return sql

# -------------------------------
# Execute SQL Query
# -------------------------------
def read_sql_query(sql, db):
    try:
        conn = sqlite3.connect(db)
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        conn.commit()
        conn.close()
        return rows
    except Exception as e:
        return f"Error: {e}"

# -------------------------------
# Prompt
# -------------------------------
prompt = [
"""
You are an expert in converting English questions to SQL query.

Database name: STUDENT
Columns: NAME, CLASS, SECTION

STRICT RULES:
- Return ONLY SQL query
- Do NOT include ``` or any explanation
- Do NOT include 'sql' word
- Query must be executable

Examples:
Q: How many records are present?
A: SELECT COUNT(*) FROM STUDENT;

Q: Show students in Data Science class
A: SELECT * FROM STUDENT WHERE CLASS="Data Science";
"""
]

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Text to SQL App")
st.header("💬 Ask Questions About Your Database")

question = st.text_input("Input your question:", key="input")

submit = st.button("Ask")

# -------------------------------
# On Submit
# -------------------------------
if submit and question:

    # Generate SQL
    sql_query = get_gemini_response(question, prompt)

    # Show SQL (for debugging)
    st.subheader("🧠 Generated SQL:")
    st.code(sql_query, language="sql")

    # Execute SQL
    result = read_sql_query(sql_query, "student.db")

    # Show Result
    st.subheader("📊 Result:")

    if isinstance(result, str):  # error case
        st.error(result)
    else:
        if len(result) == 0:
            st.write("No data found.")
        else:
            for row in result:
                st.write(row)