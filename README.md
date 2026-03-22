# 🚀 Universal Text-to-SQL AI App

Convert natural language into SQL queries using AI 🤖 and query your database instantly — no SQL knowledge required.

---

## 🔥 Project Overview

This project is an AI-powered application that allows users to:

* 💬 Ask questions in plain English
* 🧠 Automatically convert them into SQL queries
* 🗄️ Execute queries on a database
* 📊 View results instantly

Built using **Streamlit + Google Gemini API + SQLite**, this system acts as a **bridge between humans and databases**.

---

## 🧠 How It Works

1. User enters a question (e.g., *"Show all students in Data Science class"*)
2. Gemini model converts it into SQL
3. SQL query is executed on the database
4. Results are displayed in the UI

---

## ⚙️ Tech Stack

* 🐍 Python
* 🎨 Streamlit
* 🤖 Google Gemini API
* 🗄️ SQLite
* 🔐 dotenv

---

## 🏗️ Project Structure

```
text_to_sql/
│
├── app.py              # Main Streamlit app
├── student.db         # SQLite database
├── test.py            # Model testing script
├── .env               # API keys (not pushed to GitHub)
├── requirements.txt   # Dependencies
└── README.md          # Project documentation
```

---

## 🚀 Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/text-to-sql.git
cd text-to-sql
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
.\venv\Scripts\Activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

---

### 5️⃣ Run the App

```bash
python -m streamlit run app.py
```

---

## 💡 Example Queries

* "Show all students"
* "Count total number of students"
* "Show students in Data Science class"

---

## ⚠️ Limitations

* Currently works with a **fixed schema (STUDENT table)**
* Requires correct column names
* Limited to simple queries

---

## 🚀 Future Improvements

* 🔄 Dynamic schema detection
* 📂 CSV/Excel upload support
* 🔍 RAG-based schema retrieval
* 🔗 Multi-table query support
* 🌐 Deploy on cloud (AWS / GCP)


