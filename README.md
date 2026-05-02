# 📚 Library Management System

A Python Tkinter desktop application for managing library memberships and book borrowing records, backed by MySQL.

---

## 📁 Folder Structure

```
LibraryManagementSystem/
│
├── LibraryManagementSystem.py   # Main application (single file)
├── requirements.txt             # Python dependencies
├── setup_database.sql           # MySQL table creation script
├── README.md
│
└── assets/                      # All image assets (place your images here)
    ├── lib_bg.jpg
    ├── login.png
    ├── usernamelogo.png
    ├── password.png
    ├── regBG.jpg
    ├── LMS_bg.jpg
    ├── registerNow.png          # optional (falls back to text button)
    └── login-button.png         # optional (falls back to text button)
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/LibraryManagementSystem.git
cd LibraryManagementSystem
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up MySQL database

```bash
mysql -u root -p < setup_database.sql
```

### 4. Configure your database password

Open `LibraryManagementSystem.py` and update the `get_connection()` function if your MySQL password differs:

```python
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD_HERE",   # ← change this
        database="mydata"
    )
```

### 5. Add your assets

Place all image files inside the `assets/` folder (see folder structure above).

### 6. Run the application

```bash
python LibraryManagementSystem.py
```

---

## 🔑 Quick Admin Login (no database needed)

- **Username:** `kapu`
- **Password:** `ashu`

---

## 🛠️ Requirements

- Python 3.8+
- MySQL 5.7+ or 8.x
- Tkinter (included with most Python installations)
