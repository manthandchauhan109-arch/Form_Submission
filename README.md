# User Info Submission Form 📝

A simple Streamlit form application that collects student/user grade and name details and stores them in a MySQL database using `pymysql`.

## Features

- Clean Streamlit submission form (`st.form("user_form")`) with `grade` and `name` inputs.
- Connects to a local MySQL database (`manthanstudent`) via `pymysql`.
- Inserts submitted records into the `result` table and displays success, warning, or error feedback.

## Project Structure

```text
Form_Submission/
├── main.py           # Main Streamlit application
├── requirements.txt  # Python dependencies
├── .gitignore        # Git ignore rules
└── README.md         # Project documentation
```

## Prerequisites

- Python 3.8+
- MySQL Server (e.g., MySQL, WAMP, or XAMPP running on `localhost`)
- `streamlit`
- `pymysql`

## Database Setup

Before running the app, create the database and `result` table in MySQL:

```sql
CREATE DATABASE IF NOT EXISTS manthanstudent;
USE manthanstudent;

CREATE TABLE IF NOT EXISTS result (
    id INT AUTO_INCREMENT PRIMARY KEY,
    rgrade VARCHAR(100) NOT NULL,
    rname VARCHAR(100)
);
```

> **Note:** Update the `host`, `user`, `password`, and `database` values inside `get_connection()` in `main.py` to match your local MySQL configuration.

## Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/manthandchauhan109-arch/Form_Submission.git
   cd Form_Submission
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**
   ```bash
   streamlit run main.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Code Overview (`main.py`)

- `get_connection()`: Opens a `pymysql` connection to the `manthanstudent` MySQL database.
- **Form handling**: Validates that `grade` is non-empty, inserts `(rgrade, rname)` into `result`, commits the transaction, and closes the cursor and connection.
