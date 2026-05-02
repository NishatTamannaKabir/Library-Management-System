"""
Library Management System
Author: (Nishat Tamanna Kabir)
Description: A Tkinter-based Library Management System with Login, Register,
             and Dashboard features backed by MySQL.
"""

import os
import datetime
import tkinter
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector

# ══════════════════════════════════════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════════════════════════════════════

# Base directory — always relative to this script, regardless of OS / clone location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def asset(filename: str) -> str:
    """Return the absolute path for a file inside the 'assets/' folder."""
    return os.path.join(BASE_DIR, "assets", filename)


def get_connection():
    """Return a fresh MySQL connection using the project's credentials."""
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="nish22",       # ← change if your MySQL password differs
        database="mydata"
    )


# ══════════════════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════

def main():
    win = Tk()
    Login_Window(win)
    win.mainloop()


# ══════════════════════════════════════════════════════════════════════════════
#  LOGIN WINDOW
# ══════════════════════════════════════════════════════════════════════════════

class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")

        # ── Background ───────────────────────────────────────────────────────
        img = Image.open(asset("lib_bg.jpg"))
        img = img.resize((1550, 800), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.bg).place(
            x=0, y=0, relwidth=1, relheight=1)

        # ── Main card frame ──────────────────────────────────────────────────
        frame = Frame(self.root, bg="white", bd=0, relief="flat")
        frame.place(x=550, y=70, width=450, height=640)

        # ── Top accent bar ───────────────────────────────────────────────────
        Frame(frame, bg="#2c3e50", bd=0).place(x=0, y=0, width=450, height=6)

        # ── Avatar / login icon ──────────────────────────────────────────────
        img1 = Image.open(asset("login.png"))
        img1 = img1.resize((85, 85), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        Label(frame, image=self.photoimage1, bg="white",
              borderwidth=0).place(x=183, y=28, width=85, height=85)

        # ── Title branding ───────────────────────────────────────────────────
        Label(frame, text="LIBRARY MANAGEMENT SYSTEM",
              font=("Georgia", 11, "bold"),
              bg="white", fg="#2c3e50").place(x=0, y=122, width=450)

        Frame(frame, bg="#3498db", bd=0).place(
            x=140, y=144, width=170, height=2)

        Label(frame, text="Welcome Back",
              font=("Georgia", 18, "bold"),
              bg="white", fg="#1a252f").place(x=0, y=152, width=450)

        Label(frame, text="Sign in to your account to continue",
              font=("Arial", 9), bg="white", fg="#7f8c8d").place(x=0, y=184, width=450)

        # ── USERNAME ─────────────────────────────────────────────────────────
        Label(frame, text="👤   USERNAME",
              font=("Arial", 9, "bold"),
              bg="white", fg="#34495e", anchor="w").place(x=45, y=222, width=360)

        user_box = Frame(frame, bg="#eaf0fb", bd=0)
        user_box.place(x=45, y=244, width=360, height=42)

        self.txtuser = Entry(user_box, font=("Arial", 12), bd=0,
                             bg="#eaf0fb", fg="#1a1a2e",
                             insertbackground="#1a1a2e")
        self.txtuser.place(x=10, y=6, width=300, height=30)

        img2 = Image.open(asset("usernamelogo.png"))
        img2 = img2.resize((22, 22), Image.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        Label(user_box, image=self.photoimage2,
              bg="#eaf0fb", borderwidth=0).place(x=325, y=10, width=22, height=22)

        Frame(frame, bg="#3498db", bd=0).place(
            x=45, y=286, width=360, height=2)

        # ── PASSWORD ──────────────────────────────────────────────────────────
        Label(frame, text="🔒   PASSWORD",
              font=("Arial", 9, "bold"),
              bg="white", fg="#34495e", anchor="w").place(x=45, y=302, width=360)

        pass_box = Frame(frame, bg="#eaf0fb", bd=0)
        pass_box.place(x=45, y=324, width=360, height=42)

        self.txtpass = Entry(pass_box, font=("Arial", 12), bd=0,
                             bg="#eaf0fb", fg="#1a1a2e",
                             show="•", insertbackground="#1a1a2e")
        self.txtpass.place(x=10, y=6, width=300, height=30)

        img3 = Image.open(asset("password.png"))
        img3 = img3.resize((22, 22), Image.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        Label(pass_box, image=self.photoimage3,
              bg="#eaf0fb", borderwidth=0).place(x=325, y=10, width=22, height=22)

        Frame(frame, bg="#3498db", bd=0).place(
            x=45, y=366, width=360, height=2)

        # ── LOGIN button ──────────────────────────────────────────────────────
        loginbtn = Button(frame, command=self.login,
                          text="🔓   LOGIN",
                          font=("Arial", 13, "bold"),
                          bg="#2c3e50", fg="white", bd=0,
                          cursor="hand2",
                          activebackground="#3498db",
                          activeforeground="white",
                          relief="flat")
        loginbtn.place(x=45, y=392, width=360, height=46)
        loginbtn.bind("<Enter>", lambda e: loginbtn.config(bg="#3498db"))
        loginbtn.bind("<Leave>", lambda e: loginbtn.config(bg="#2c3e50"))

        # ── Divider ───────────────────────────────────────────────────────────
        Frame(frame, bg="#e0e0e0").place(x=45,  y=460, width=148, height=1)
        Label(frame, text="OR", font=("Arial", 8),
              bg="white", fg="#aaaaaa").place(x=210, y=453)
        Frame(frame, bg="#e0e0e0").place(x=258, y=460, width=147, height=1)

        # ── Forgot Password ───────────────────────────────────────────────────
        Button(frame, text="Forgot Password",
               command=self.forgot_password_window,
               font=("Arial", 9, "underline"),
               bg="white", fg="#3498db", bd=0,
               cursor="hand2",
               activebackground="white",
               activeforeground="#2980b9").place(x=45, y=478)

        # ── New User Register ─────────────────────────────────────────────────
        Button(frame, text="New User Register",
               command=self.register_window,
               font=("Arial", 9, "underline"),
               bg="white", fg="#3498db", bd=0,
               cursor="hand2",
               activebackground="white",
               activeforeground="#2980b9").place(x=310, y=478)

        # ── Footer ───────────────────────────────────────────────────────────
        Label(frame,
              text="© 2026 Library Management System  |  All Rights Reserved",
              font=("Arial", 7), bg="white", fg="#bdc3c7").place(x=0, y=610, width=450)

    # ── Actions ──────────────────────────────────────────────────────────────

    def register_window(self):
        self.new_window = Toplevel(self.root)
        Register(self.new_window)

    def login(self):
        username = self.txtuser.get().strip()
        password = self.txtpass.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        # Hard-coded admin shortcut
        if username == "kapu" and password == "ashu":
            messagebox.showinfo(
                "Success", "Welcome to Library Management System")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM register WHERE email=%s AND password=%s",
                (username, password)
            )
            row = cursor.fetchone()
            conn.close()

            if row is None:
                messagebox.showerror("Error", "Invalid Username or Password")
            else:
                if messagebox.askyesno("Access", "Access only admin?"):
                    self.root.withdraw()
                    self.new_window = Toplevel()
                    LibraryManagementSystem(self.new_window, self.root)

        except mysql.connector.Error as e:
            messagebox.showerror(
                "Database Error", f"Cannot connect to database:\n{e}")

    # ── Forgot Password ───────────────────────────────────────────────────────

    def forgot_password_window(self):
        email = self.txtuser.get().strip()
        if not email:
            messagebox.showerror(
                "Error", "Please enter your email address to reset your password")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM register WHERE email=%s", (email,))
            row = cursor.fetchone()
            conn.close()

            if row is None:
                messagebox.showerror("Error", "Please enter a valid Username")
                return

            self.root2 = Toplevel()
            self.root2.title("Forgot Password")
            self.root2.geometry("400x560+590+140")
            self.root2.resizable(False, False)
            self.root2.configure(bg="white")

            ACCENT = "#3498db"
            LBL_FONT = ("Arial", 11, "bold")
            ENTRY_FONT = ("Arial", 11)
            LBL_FG = "#2c3e50"

            # Blue header
            header = Frame(self.root2, bg=ACCENT, height=65)
            header.place(x=0, y=0, relwidth=1)
            Label(header, text="Forgot Password",
                  font=("Arial", 20, "bold"),
                  bg=ACCENT, fg="white").place(relx=0.5, rely=0.5, anchor="center")

            # Security Question
            Label(self.root2, text="Select Security Question",
                  font=LBL_FONT, bg="white", fg=LBL_FG).place(x=40, y=90)
            self.combo_security_Q = ttk.Combobox(
                self.root2, font=("Arial", 11), state="readonly")
            self.combo_security_Q["values"] = (
                "Select", "Your Date Of Birth", "Your Favourite Book", "Your Pet Name")
            self.combo_security_Q.place(x=40, y=118, width=320, height=32)
            self.combo_security_Q.current(0)

            # Security Answer
            Label(self.root2, text="Security Answer",
                  font=LBL_FONT, bg="white", fg=LBL_FG).place(x=40, y=170)
            self.txt_security = ttk.Entry(self.root2, font=ENTRY_FONT)
            self.txt_security.place(x=40, y=198, width=320, height=32)

            # New Password
            Label(self.root2, text="New Password",
                  font=LBL_FONT, bg="white", fg=LBL_FG).place(x=40, y=250)
            self.txt_newpass = ttk.Entry(self.root2, font=ENTRY_FONT, show="*")
            self.txt_newpass.place(x=40, y=278, width=320, height=32)

            # Confirm Password
            Label(self.root2, text="Confirm Password",
                  font=LBL_FONT, bg="white", fg=LBL_FG).place(x=40, y=330)
            self.txt_confirmpass = ttk.Entry(
                self.root2, font=ENTRY_FONT, show="*")
            self.txt_confirmpass.place(x=40, y=358, width=320, height=32)

            # Reset Button
            Button(self.root2, text="RESET PASSWORD",
                   font=("Arial", 11, "bold"),
                   bg=ACCENT, fg="white", bd=0, cursor="hand2",
                   activebackground="#2980b9", activeforeground="white",
                   command=self.reset_pass).place(x=100, y=460, width=200, height=42)

        except mysql.connector.Error as e:
            messagebox.showerror(
                "Database Error", f"Cannot connect to database:\n{e}")

    def reset_pass(self):
        if self.combo_security_Q.get() == "Select":
            messagebox.showerror(
                "Error", "Select security question", parent=self.root2)
        elif not self.txt_security.get():
            messagebox.showerror(
                "Error", "Please enter the answer", parent=self.root2)
        elif not self.txt_newpass.get():
            messagebox.showerror(
                "Error", "Please enter the new password", parent=self.root2)
        elif not self.txt_confirmpass.get():
            messagebox.showerror(
                "Error", "Please confirm the new password", parent=self.root2)
        elif self.txt_newpass.get() != self.txt_confirmpass.get():
            messagebox.showerror(
                "Error", "Passwords do not match", parent=self.root2)
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT * FROM register WHERE email=%s AND securityQ=%s AND securityA=%s",
                    (self.txtuser.get(), self.combo_security_Q.get(),
                     self.txt_security.get())
                )
                row = cursor.fetchone()
                if row is None:
                    messagebox.showerror(
                        "Error", "Please enter correct answer", parent=self.root2)
                else:
                    cursor.execute(
                        "UPDATE register SET password=%s WHERE email=%s",
                        (self.txt_newpass.get(), self.txtuser.get())
                    )
                    conn.commit()
                    messagebox.showinfo(
                        "Info",
                        "Your password has been reset. Please login with your new password.",
                        parent=self.root2)
                    self.root2.destroy()
                conn.close()
            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error", f"Cannot connect to database:\n{e}")


# ══════════════════════════════════════════════════════════════════════════════
#  REGISTER WINDOW
# ══════════════════════════════════════════════════════════════════════════════

class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("1600x900+0+0")

        # Variables
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_securityQ = StringVar()
        self.var_securityA = StringVar()
        self.var_pass = StringVar()
        self.var_confpass = StringVar()

        # Background
        reg_bg = Image.open(asset("regBG.jpg"))
        reg_bg = reg_bg.resize((1600, 900), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(reg_bg)
        Label(self.root, image=self.bg).place(
            x=0, y=0, relwidth=1, relheight=1)

        # Left image
        self.bg1 = ImageTk.PhotoImage(file=asset("LMS_bg.jpg"))
        Label(self.root, image=self.bg1, bd=0).place(
            x=55, y=115, width=450, height=520)

        # Main frame
        frame = Frame(self.root, bg="white")
        frame.place(x=505, y=115, width=780, height=520)

        # Header bar
        header_bar = Frame(frame, bg="#1b5e20", height=70)
        header_bar.place(x=0, y=0, relwidth=1)
        Label(header_bar, text="✦  REGISTER HERE  ✦",
              font=("Georgia", 22, "bold"),
              fg="white", bg="#1b5e20").place(relx=0.5, rely=0.5, anchor="center")

        Label(frame, text="Create your account to get started",
              font=("Georgia", 9, "italic"),
              fg="#666666", bg="white").place(x=0, y=70, width=780)

        Frame(frame, bg="#2e7d32", height=2).place(x=0, y=88, relwidth=1)

        # Styles
        LBL_FONT = ("Georgia", 11, "bold")
        ENTRY_FONT = ("Arial", 12)
        LBL_FG = "#1a1a1a"
        ENTRY_W = 290
        ENTRY_H = 30
        COL1_X = 40
        COL2_X = 420

        style = ttk.Style()
        style.configure("Custom.TEntry",
                        fieldbackground="#f9f9f9",
                        bordercolor="#cccccc",
                        lightcolor="#cccccc",
                        darkcolor="#cccccc",
                        padding=4)

        rows = [
            (100, 122),   # ROW 1
            (168, 190),   # ROW 2
            (236, 258),   # ROW 3
            (304, 326),   # ROW 4
        ]
        CHK_Y = 374
        BTN_Y = 420

        def lbl(text, x, y):
            Label(frame, text=text, font=LBL_FONT,
                  bg="white", fg=LBL_FG).place(x=x, y=y)

        def ent(var, x, y, show=None):
            kw = dict(textvariable=var, font=ENTRY_FONT, style="Custom.TEntry")
            if show:
                kw["show"] = show
            e = ttk.Entry(frame, **kw)
            e.place(x=x, y=y, width=ENTRY_W, height=ENTRY_H)
            return e

        # ROW 1
        lbl("First Name",  COL1_X, rows[0][0])
        ent(self.var_fname,     COL1_X, rows[0][1])
        lbl("Last Name",   COL2_X, rows[0][0])
        ent(self.var_lname,     COL2_X, rows[0][1])
        # ROW 2
        lbl("Contact No.", COL1_X, rows[1][0])
        ent(self.var_contact,   COL1_X, rows[1][1])
        lbl("Email",       COL2_X, rows[1][0])
        ent(self.var_email,     COL2_X, rows[1][1])
        # ROW 3 — Security Q / A
        lbl("Select Security Question", COL1_X, rows[2][0])
        self.combo_security_Q = ttk.Combobox(
            frame, textvariable=self.var_securityQ,
            font=("Arial", 11), state="readonly")
        self.combo_security_Q["values"] = (
            "Select", "Your Date Of Birth", "Your Favourite Book", "Your Pet Name")
        self.combo_security_Q.place(
            x=COL1_X, y=rows[2][1], width=ENTRY_W, height=ENTRY_H)
        self.combo_security_Q.current(0)
        lbl("Security Answer", COL2_X, rows[2][0])
        ent(self.var_securityA, COL2_X, rows[2][1])
        # ROW 4
        lbl("Password",         COL1_X, rows[3][0])
        ent(self.var_pass,     COL1_X, rows[3][1], show="*")
        lbl("Confirm Password", COL2_X, rows[3][0])
        ent(self.var_confpass, COL2_X, rows[3][1], show="*")

        # Terms checkbox
        self.var_check = IntVar()
        Checkbutton(frame,
                    text="  I Agree to the Terms & Conditions",
                    variable=self.var_check,
                    font=("Georgia", 10, "bold"),
                    onvalue=1, offvalue=0,
                    bg="white", fg="#333333",
                    activebackground="white",
                    activeforeground="#2e7d32",
                    cursor="hand2",
                    selectcolor="white").place(x=COL1_X, y=CHK_Y)

        BTN_W = 200
        BTN_H = 50

        # Register Now button
        try:
            img_raw = Image.open(asset("registerNow.png")).convert("RGBA")
            img_raw = img_raw.resize((BTN_W, BTN_H), Image.LANCZOS)
            self.photoimage1 = ImageTk.PhotoImage(img_raw)
            Button(frame, image=self.photoimage1,
                   borderwidth=0, highlightthickness=0,
                   relief="flat", cursor="hand2",
                   command=self.register_data,
                   bg="white", activebackground="white").place(x=COL1_X, y=BTN_Y, width=BTN_W, height=BTN_H)
        except Exception:
            Button(frame, text="Register Now",
                   command=self.register_data,
                   font=("Georgia", 11, "bold"),
                   bg="#2e7d32", fg="white",
                   borderwidth=0, highlightthickness=0,
                   relief="flat", cursor="hand2",
                   activebackground="#1b5e20", activeforeground="white").place(
                       x=COL1_X, y=BTN_Y, width=BTN_W, height=BTN_H)

        # Login button
        try:
            img1_raw = Image.open(asset("login-button.png")).convert("RGBA")
            img1_raw = img1_raw.resize((BTN_W, BTN_H), Image.LANCZOS)
            self.photoimage2 = ImageTk.PhotoImage(img1_raw)
            Button(frame, image=self.photoimage2,
                   command=self.return_login,
                   borderwidth=0, highlightthickness=0,
                   relief="flat", cursor="hand2",
                   bg="white", activebackground="white").place(x=COL2_X, y=BTN_Y, width=BTN_W, height=BTN_H)
        except Exception:
            Button(frame, text="Login",
                   font=("Georgia", 11, "bold"),
                   bg="#1565c0", fg="white",
                   command=self.return_login,
                   borderwidth=0, highlightthickness=0,
                   relief="flat", cursor="hand2",
                   activebackground="#0d47a1", activeforeground="white").place(
                       x=COL2_X, y=BTN_Y, width=BTN_W, height=BTN_H)

    def register_data(self):
        if (not self.var_fname.get() or not self.var_email.get()
                or self.var_securityQ.get() == "Select"):
            messagebox.showerror("Error", "All fields are required")
        elif self.var_pass.get() != self.var_confpass.get():
            messagebox.showerror(
                "Error", "Passwords do not match! Please re-enter correctly.")
        elif self.var_check.get() == 0:
            messagebox.showerror(
                "Error", "Please agree to our terms & conditions")
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT * FROM register WHERE email=%s", (self.var_email.get(),))
                if cursor.fetchone():
                    messagebox.showerror(
                        "Error", "User already exists, please try another email")
                else:
                    cursor.execute(
                        "INSERT INTO register VALUES(%s,%s,%s,%s,%s,%s,%s)",
                        (self.var_fname.get(), self.var_lname.get(),
                         self.var_contact.get(), self.var_email.get(),
                         self.var_securityQ.get(), self.var_securityA.get(),
                         self.var_pass.get()))
                    conn.commit()
                    messagebox.showinfo("Success", "Registration Successful!")
                conn.close()
            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error", f"Cannot connect to database:\n{e}")

    def return_login(self):
        self.root.destroy()


# ══════════════════════════════════════════════════════════════════════════════
#  LIBRARY MANAGEMENT SYSTEM — MAIN DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════

class LibraryManagementSystem:
    def __init__(self, root, login_root=None):
        self.root = root
        self.login_root = login_root
        self.root.title("Library Management System")
        self.root.geometry("1550x800+0+0")
        self.root.configure(bg="#f0f4f8")

        # Colour palette
        BG = "#f0f4f8"
        PANEL_BG = "#ffffff"
        ACCENT = "#2563eb"
        GREEN = "#16a34a"
        BORDER = "#e2e8f0"
        TEXT_DARK = "#1e293b"
        TEXT_MID = "#475569"
        ENTRY_BG = "#f8fafc"
        HDR_BG = "#2563eb"
        HDR_FG = "#ffffff"
        ROW_ALT = "#f1f5f9"
        SEL_BG = "#dbeafe"

        # Variables
        self.member_var = StringVar()
        self.prn_var = StringVar()
        self.id_var = StringVar()
        self.firstname_var = StringVar()
        self.lastname_var = StringVar()
        self.address1_var = StringVar()
        self.address2_var = StringVar()
        self.postcode_var = StringVar()
        self.mobile_var = StringVar()
        self.bookid_var = StringVar()
        self.booktitle_var = StringVar()
        self.author_var = StringVar()
        self.dateborrowed_var = StringVar()
        self.datedue_var = StringVar()
        self.daysonbook_var = StringVar()
        self.lateratefine_var = StringVar()
        self.dateoverdue_var = StringVar()
        self.finalprice_var = StringVar()

        # ── TITLE BAR ───────────────────────────────────────────────────────
        title_bar = Frame(self.root, bg=ACCENT, height=70)
        title_bar.pack(side=TOP, fill=X)
        title_bar.pack_propagate(False)

        Label(title_bar, text="📚  LIBRARY MANAGEMENT SYSTEM",
              bg=ACCENT, fg="white",
              font=("Segoe UI", 28, "bold")).pack(side=LEFT, padx=30, pady=15)

        Label(title_bar,
              text=datetime.datetime.today().strftime("  %A, %d %B %Y  "),
              bg=ACCENT, fg="#bfdbfe",
              font=("Segoe UI", 11)).pack(side=RIGHT, padx=30, pady=20)

        # ── MAIN CONTENT ────────────────────────────────────────────────────
        content = Frame(self.root, bg=BG)
        content.pack(fill=BOTH, expand=True, padx=14, pady=10)

        # ── LEFT PANEL — Membership Info ─────────────────────────────────────
        left_panel = Frame(content, bg=PANEL_BG,
                           highlightbackground=BORDER, highlightthickness=1)
        left_panel.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 6))

        Frame(left_panel, bg=ACCENT, height=4).pack(fill=X)
        Label(left_panel, text="Library Membership Information",
              bg=PANEL_BG, fg=ACCENT,
              font=("Segoe UI", 12, "bold")).pack(anchor=W, padx=16, pady=(10, 6))

        form_frame = Frame(left_panel, bg=PANEL_BG)
        form_frame.pack(fill=BOTH, expand=True, padx=16, pady=6)

        LBL_FONT = ("Segoe UI", 10, "bold")
        ENTRY_FONT = ("Segoe UI", 10)

        def make_entry(parent, row, col_lbl, col_ent, text, var):
            Label(parent, text=text, bg=PANEL_BG, fg=TEXT_MID,
                  font=LBL_FONT, anchor=W).grid(
                row=row, column=col_lbl, sticky=W, padx=(0, 8), pady=5)
            e = Entry(parent, textvariable=var, font=ENTRY_FONT,
                      bg=ENTRY_BG, fg=TEXT_DARK, relief=FLAT,
                      highlightbackground=BORDER, highlightthickness=1,
                      insertbackground=ACCENT, width=26)
            e.grid(row=row, column=col_ent, sticky=EW, pady=5, padx=(0, 16))
            return e

        # Member Type combobox
        Label(form_frame, text="Member Type", bg=PANEL_BG,
              fg=TEXT_MID, font=LBL_FONT, anchor=W).grid(
            row=0, column=0, sticky=W, padx=(0, 8), pady=5)
        comMember = ttk.Combobox(form_frame, textvariable=self.member_var,
                                 font=ENTRY_FONT, width=24, state="readonly")
        comMember["value"] = ("Admin Staff", "Student", "Lecturer")
        comMember.current(0)
        comMember.grid(row=0, column=1, sticky=EW, pady=5, padx=(0, 16))

        # Left column entries
        make_entry(form_frame, 1, 0, 1, "PRN NO:",    self.prn_var)
        make_entry(form_frame, 2, 0, 1, "ID NO:",     self.id_var)
        make_entry(form_frame, 3, 0, 1, "First Name", self.firstname_var)
        make_entry(form_frame, 4, 0, 1, "Last Name",  self.lastname_var)
        make_entry(form_frame, 5, 0, 1, "Address1",   self.address1_var)
        make_entry(form_frame, 6, 0, 1, "Address2",   self.address2_var)
        make_entry(form_frame, 7, 0, 1, "Post Code",  self.postcode_var)
        make_entry(form_frame, 8, 0, 1, "Mobile",     self.mobile_var)

        # Right column entries
        make_entry(form_frame, 0, 2, 3, "Book ID:",          self.bookid_var)
        make_entry(form_frame, 1, 2, 3, "Book Title:",
                   self.booktitle_var)
        make_entry(form_frame, 2, 2, 3, "Author Name:",      self.author_var)
        make_entry(form_frame, 3, 2, 3, "Date Borrowed:",
                   self.dateborrowed_var)
        make_entry(form_frame, 4, 2, 3, "Date Due:",         self.datedue_var)
        make_entry(form_frame, 5, 2, 3, "Days On Book:",
                   self.daysonbook_var)
        make_entry(form_frame, 6, 2, 3, "Late Return Fine:",
                   self.lateratefine_var)
        make_entry(form_frame, 7, 2, 3, "Date Over Date:",
                   self.dateoverdue_var)
        make_entry(form_frame, 8, 2, 3, "Actual Price:",
                   self.finalprice_var)

        form_frame.columnconfigure(1, weight=1)
        form_frame.columnconfigure(3, weight=1)

        # ── RIGHT PANEL — Book Details ───────────────────────────────────────
        right_panel = Frame(content, bg=PANEL_BG, width=420,
                            highlightbackground=BORDER, highlightthickness=1)
        right_panel.pack(side=RIGHT, fill=BOTH, padx=(6, 0))
        right_panel.pack_propagate(False)

        Frame(right_panel, bg=GREEN, height=4).pack(fill=X)
        Label(right_panel, text="Book Details",
              bg=PANEL_BG, fg=GREEN,
              font=("Segoe UI", 12, "bold")).pack(anchor=W, padx=16, pady=(10, 6))

        book_inner = Frame(right_panel, bg=PANEL_BG)
        book_inner.pack(fill=BOTH, expand=True, padx=10, pady=6)

        self.listBox = Listbox(book_inner, font=("Segoe UI", 10),
                               bg=ENTRY_BG, fg=TEXT_DARK,
                               selectbackground=ACCENT, selectforeground="white",
                               relief=FLAT, highlightbackground=BORDER,
                               highlightthickness=1, activestyle="none",
                               width=22, height=18)
        self.listBox.bind("<<ListboxSelect>>", self.SelectBook)
        self.listBox.pack(side=LEFT, fill=BOTH, expand=True)

        listScrollbar = Scrollbar(book_inner, orient=VERTICAL,
                                  command=self.listBox.yview)
        listScrollbar.pack(side=LEFT, fill=Y)
        self.listBox.config(yscrollcommand=listScrollbar.set)

        self.txtBox = Text(book_inner, font=("Segoe UI", 9),
                           width=26, height=18, padx=8, pady=8,
                           bg=ENTRY_BG, fg=TEXT_DARK, relief=FLAT,
                           highlightbackground=BORDER, highlightthickness=1,
                           insertbackground=ACCENT, wrap=WORD)
        self.txtBox.pack(side=LEFT, fill=BOTH, expand=True, padx=(6, 0))

        listBooks = [
            "Head First Book", "Learn Python The Hard Way", "Python Programming",
            "Secrete Rahshy", "Python Cookbook", "Intro to Machine Learning",
            "Rich Dad Poor Dad", "Think and Grow Rich", "The Psychology of Money",
            "Ikigai", "Deep Work", "The Power of Your Subconscious Mind",
            "To Kill a Mockingbird", "1984", "Harry Potter and the Sorcerer's Stone",
            "The Great Gatsby", "The Catcher in the Rye", "Pride and Prejudice",
            "Introduction to Algorithms", "Clean Code", "Python Crash Course",
            "Automate the Boring Stuff with Python", "Head First Java",
            "Computer Networking: A Top-Down Approach",
            "Sapiens: A Brief History of Humankind", "Homo Deus",
            "21 Lessons for the 21st Century", "The Book Thief", "The Kite Runner",
            "A Thousand Splendid Suns", "The Fault in Our Stars",
            "Looking for Alaska", "Paper Towns", "The Perks of Being a Wallflower",
            "Distributed Systems: Concepts and Design", "Computer Networks",
            "Digital Design and Computer Architecture", "Programming Pearls",
            "Refactoring", "Working Effectively with Legacy Code",
            "Soft Skills: The Software Developer's Life Manual",
            "Clean Architecture", "Site Reliability Engineering",
            "Designing Data-Intensive Applications",
        ]
        for item in listBooks:
            self.listBox.insert(END, item)

        # ── BUTTON BAR ──────────────────────────────────────────────────────
        btn_bar = Frame(self.root, bg=PANEL_BG,
                        highlightbackground=BORDER, highlightthickness=1, height=58)
        btn_bar.pack(fill=X, padx=14, pady=(0, 8))
        btn_bar.pack_propagate(False)

        def styled_btn(parent, text, cmd, bg, hover):
            b = Button(parent, text=text, command=cmd,
                       bg=bg, fg="white", relief=FLAT,
                       font=("Segoe UI", 10, "bold"),
                       padx=20, pady=8, cursor="hand2",
                       activebackground=hover, activeforeground="white", bd=0)
            b.pack(side=LEFT, padx=8, pady=10)
            return b

        styled_btn(btn_bar, "＋  Add Data",
                   self.add_data,  "#2563eb", "#1d4ed8")
        styled_btn(btn_bar, "👁  Show Data",
                   self.showData,  "#0891b2", "#0e7490")
        styled_btn(btn_bar, "✏  Update",
                   self.update,    "#16a34a", "#15803d")
        styled_btn(btn_bar, "🗑  Delete",
                   self.delete,    "#ef4444", "#dc2626")
        styled_btn(btn_bar, "↺  Reset",     self.reset,
                   "#6b7280", "#4b5563")
        styled_btn(btn_bar, "✕  Exit",      self.iExit,
                   "#1e293b", "#0f172a")

        # ── TABLE ────────────────────────────────────────────────────────────
        table_outer = Frame(self.root, bg=PANEL_BG,
                            highlightbackground=BORDER, highlightthickness=1)
        table_outer.pack(fill=BOTH, expand=True, padx=14, pady=(0, 10))

        Frame(table_outer, bg=ACCENT, height=3).pack(fill=X)

        tbl_header = Frame(table_outer, bg=PANEL_BG)
        tbl_header.pack(fill=X, padx=12, pady=(6, 2))
        Label(tbl_header, text="Member Records",
              bg=PANEL_BG, fg=ACCENT,
              font=("Segoe UI", 11, "bold")).pack(side=LEFT)

        tbl_frame = Frame(table_outer, bg=PANEL_BG)
        tbl_frame.pack(fill=BOTH, expand=True, padx=8, pady=(0, 8))

        xscroll = ttk.Scrollbar(tbl_frame, orient=HORIZONTAL)
        yscroll = ttk.Scrollbar(tbl_frame, orient=VERTICAL)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Pro.Treeview",
                        background=PANEL_BG, foreground=TEXT_DARK,
                        rowheight=30, fieldbackground=PANEL_BG,
                        font=("Segoe UI", 9), borderwidth=0)
        style.configure("Pro.Treeview.Heading",
                        background=HDR_BG, foreground=HDR_FG,
                        font=("Segoe UI", 9, "bold"),
                        relief=FLAT, padding=6)
        style.map("Pro.Treeview",
                  background=[("selected", SEL_BG)],
                  foreground=[("selected", TEXT_DARK)])

        columns = (
            "membertype", "prnno", "title", "firstname", "lastname",
            "address1", "address2", "postid", "mobile", "bookid",
            "booktitle", "author", "dateborrowed", "datedue",
            "daysonbook", "latereturnfine", "dateoverdue", "finalprice"
        )
        self.library_table = ttk.Treeview(
            tbl_frame, style="Pro.Treeview", columns=columns,
            xscrollcommand=xscroll.set, yscrollcommand=yscroll.set)

        xscroll.pack(side=BOTTOM, fill=X)
        yscroll.pack(side=RIGHT,  fill=Y)
        xscroll.config(command=self.library_table.xview)
        yscroll.config(command=self.library_table.yview)

        headers = {
            "membertype":     "Member Type",
            "prnno":          "PRN No.",
            "title":          "Title",
            "firstname":      "First Name",
            "lastname":       "Last Name",
            "address1":       "Address1",
            "address2":       "Address2",
            "postid":         "Post ID",
            "mobile":         "Mobile Number",
            "bookid":         "Book ID",
            "booktitle":      "Book Title",
            "author":         "Author",
            "dateborrowed":   "Date Borrowed",
            "datedue":        "Date Due",
            "daysonbook":     "Days On Book",
            "latereturnfine": "Late Return Fine",
            "dateoverdue":    "Date Overdue",
            "finalprice":     "Final Price",
        }
        for col, heading in headers.items():
            self.library_table.heading(col, text=heading)
            self.library_table.column(col, width=115, anchor=CENTER)

        self.library_table["show"] = "headings"
        self.library_table.pack(fill=BOTH, expand=True)
        self.library_table.tag_configure("oddrow",  background=PANEL_BG)
        self.library_table.tag_configure("evenrow", background=ROW_ALT)

        self.fetch_data()
        self.library_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ── Methods ──────────────────────────────────────────────────────────────

    def SelectBook(self, event=""):
        if not self.listBox.curselection():
            return
        value = self.listBox.get(self.listBox.curselection())
        d1 = datetime.datetime.today()
        d3 = d1 + datetime.timedelta(days=15)

        book_data = {
            "Head First Book":           ("BKID5454", "Python Manual",             "Paul Berry",        "Rs.788"),
            "Learn Python The Hard Way": ("BKID8796", "Basics of Python",          "ZED A.SHAW",        "Rs.725"),
            "Python Programming":        ("BKID1245", "Introduction to python CS", "John Zhelle",       "Rs.500"),
            "Secrete Rahshy":            ("BKID2000", "Basic of Python",           "Ref.Kapil Kamble",  "Rs.289"),
            "Python Cookbook":           ("BKID8796", "Basic of Python",           "Ref.Kapil Kamble",  "Rs.354"),
            "Intro to Machine Learning": ("BKID9994", "Introduction to ML",        "Sarah Guaido",      "Rs.725"),
        }

        if value in book_data:
            bid, btitle, author, price = book_data[value]
            self.bookid_var.set(bid)
            self.booktitle_var.set(btitle)
            self.author_var.set(author)
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(str(d3.date()))
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set(price)

    def add_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO library(Member, PRN_NO, ID, FirstName, LastName, Address1, Address2,"
                " Post_ID, Mobile, BookId, BookTitle, Author, DateBorrowed, DateDue, DaysOfBook,"
                " LateReturnFine, DateOverDue, FinalPrice)"
                " VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (self.member_var.get(), self.prn_var.get(), self.id_var.get(),
                 self.firstname_var.get(), self.lastname_var.get(),
                 self.address1_var.get(), self.address2_var.get(),
                 self.postcode_var.get(), self.mobile_var.get(),
                 self.bookid_var.get(), self.booktitle_var.get(),
                 self.author_var.get(), self.dateborrowed_var.get(),
                 self.datedue_var.get(), self.daysonbook_var.get(),
                 self.lateratefine_var.get(), self.dateoverdue_var.get(),
                 self.finalprice_var.get()))
            conn.commit()
            conn.close()
            self.fetch_data()
            messagebox.showinfo(
                "Success", "Member has been inserted successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE library SET Member=%s, ID=%s, FirstName=%s, LastName=%s, Address1=%s,"
                " Address2=%s, Post_ID=%s, Mobile=%s, BookId=%s, BookTitle=%s, Author=%s,"
                " DateBorrowed=%s, DateDue=%s, DaysOfBook=%s, LateReturnFine=%s, DateOverDue=%s,"
                " FinalPrice=%s WHERE PRN_NO=%s",
                (self.member_var.get(), self.id_var.get(),
                 self.firstname_var.get(), self.lastname_var.get(),
                 self.address1_var.get(), self.address2_var.get(),
                 self.postcode_var.get(), self.mobile_var.get(),
                 self.bookid_var.get(), self.booktitle_var.get(),
                 self.author_var.get(), self.dateborrowed_var.get(),
                 self.datedue_var.get(), self.daysonbook_var.get(),
                 self.lateratefine_var.get(), self.dateoverdue_var.get(),
                 self.finalprice_var.get(), self.prn_var.get()))
            conn.commit()
            conn.close()
            self.fetch_data()
            self.reset()
            messagebox.showinfo("Success", "Member has been Updated")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def fetch_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM library")
            rows = cursor.fetchall()
            conn.close()
            self.library_table.delete(*self.library_table.get_children())
            for idx, row in enumerate(rows):
                tag = "evenrow" if idx % 2 == 0 else "oddrow"
                self.library_table.insert("", END, values=row, tags=(tag,))
        except Exception as e:
            messagebox.showerror("Fetch Error", str(e))

    def get_cursor(self, event=""):
        cursor_row = self.library_table.focus()
        content = self.library_table.item(cursor_row)
        row = content["values"]
        if row:
            self.member_var.set(row[0])
            self.prn_var.set(row[1])
            self.id_var.set(row[2])
            self.firstname_var.set(row[3])
            self.lastname_var.set(row[4])
            self.address1_var.set(row[5])
            self.address2_var.set(row[6])
            self.postcode_var.set(row[7])
            self.mobile_var.set(row[8])
            self.bookid_var.set(row[9])
            self.booktitle_var.set(row[10])
            self.author_var.set(row[11])
            self.dateborrowed_var.set(row[12])
            self.datedue_var.set(row[13])
            self.daysonbook_var.set(row[14])
            self.lateratefine_var.set(row[15])
            self.dateoverdue_var.set(row[16])
            self.finalprice_var.set(row[17])

    def showData(self):
        self.txtBox.delete("1.0", END)
        fields = [
            ("Member Type",   self.member_var),
            ("PNR No",        self.prn_var),
            ("ID No",         self.id_var),
            ("First Name",    self.firstname_var),
            ("Last Name",     self.lastname_var),
            ("Address1",      self.address1_var),
            ("Address2",      self.address2_var),
            ("Post Code",     self.postcode_var),
            ("Mobile No",     self.mobile_var),
            ("Book ID",       self.bookid_var),
            ("Book Title",    self.booktitle_var),
            ("Author",        self.author_var),
            ("Date Borrowed", self.dateborrowed_var),
            ("Date Due",      self.datedue_var),
            ("Days On Book",  self.daysonbook_var),
            ("Late Rate Fine", self.lateratefine_var),
            ("Date OverDue",  self.dateoverdue_var),
            ("Final Price",   self.finalprice_var),
        ]
        for label, var in fields:
            self.txtBox.insert(END, f"{label}:\t{var.get()}\n")

    def reset(self):
        for var in (self.member_var, self.prn_var, self.id_var,
                    self.firstname_var, self.lastname_var,
                    self.address1_var, self.address2_var,
                    self.postcode_var, self.mobile_var,
                    self.bookid_var, self.booktitle_var,
                    self.author_var, self.dateborrowed_var,
                    self.datedue_var, self.daysonbook_var,
                    self.lateratefine_var, self.dateoverdue_var,
                    self.finalprice_var):
            var.set("")
        self.txtBox.delete("1.0", END)

    def delete(self):
        if not self.prn_var.get() or not self.id_var.get():
            messagebox.showerror("Error", "First select the Member")
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM library WHERE PRN_NO=%s",
                               (self.prn_var.get(),))
                conn.commit()
                conn.close()
                self.fetch_data()
                self.reset()
                messagebox.showinfo("Success", "Member has been Deleted")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def iExit(self):
        if tkinter.messagebox.askyesno("Library Management System", "Do you want to exit?"):
            self.root.destroy()
            if self.login_root is not None:
                try:
                    self.login_root.destroy()
                except Exception:
                    pass


# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    main()
