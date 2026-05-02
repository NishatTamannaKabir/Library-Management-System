from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk  # pip install pillow
from tkinter import messagebox
import tkinter
import datetime
import mysql.connector


def main():
    win = Tk()
    app = Login_Window(win)
    win.mainloop()


class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")

        img = Image.open(r"C:\Users\HP\Documents\LOGin\LMS_bg.jpg")
        img = img.resize((1550, 800), Image.LANCZOS)

        self.bg = ImageTk.PhotoImage(img)
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        frame = Frame(self.root, bg="white", bd=0, relief="flat")
        frame.place(x=575, y=130, width=400, height=530)

        img1 = Image.open(r"C:\Users\HP\Documents\LOGin\login.png")
        img1 = img1.resize((100, 100), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lblimg1 = Label(frame, image=self.photoimage1, bg="white",
                        borderwidth=0)
        lblimg1.place(x=150, y=30, width=100, height=100)

        get_str = Label(frame, text="Welcome Back", font=("Georgia", 20, "bold"),
                        bg="white", fg="#2c3e50")
        get_str.place(x=95, y=145)

        # Label
        username = Label(frame, text="Username", font=("Arial", 10, "bold"),
                         bg="white", fg="#2c3e50")
        username.place(x=40, y=225)

        self.txtuser = Entry(frame,
                             font=("Arial", 12), bd=0, bg="#f0f4f8",
                             fg="#2c3e50", insertbackground="#2c3e50")
        self.txtuser.place(x=40, y=250, width=320, height=38)

        password = Label(frame, text="Password", font=("Arial", 10, "bold"),
                         bg="white", fg="#2c3e50")
        password.place(x=40, y=308)

        self.txtpass = Entry(frame, font=("Arial", 12), bd=0, bg="#f0f4f8",
                             fg="#2c3e50", show="*", insertbackground="#2c3e50")
        self.txtpass.place(x=40, y=333, width=320, height=38)

        # ================================================Icon Images==========================================================

        img2 = Image.open(r"C:\Users\HP\Documents\LOGin\login.png")
        img2 = img2.resize((25, 25), Image.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(frame, image=self.photoimage2, bg="white",
                        borderwidth=0)
        lblimg2.place(x=340, y=250, width=25, height=25)

        img3 = Image.open(r"C:\Users\HP\Documents\LOGin\password.png")
        img3 = img3.resize((25, 25), Image.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimg3 = Label(frame, image=self.photoimage3, bg="white",
                        borderwidth=0)
        lblimg3.place(x=340, y=333, width=25, height=25)

        # login button
        loginbtn = Button(frame, command=self.login, text="LOGIN", font=("Arial", 12, "bold"),
                          bg="#3498db", fg="white", bd=0, cursor="hand2",
                          activebackground="#2980b9", activeforeground="white")
        loginbtn.place(x=135, y=400, width=120, height=35)

        # register button
        registerbtn = Button(frame, text="Create Account", command=self.register_window, font=("Arial", 9, "underline"),
                             bg="white", fg="#3498db", bd=0, cursor="hand2", activebackground="#2980b9", activeforeground="white")
        registerbtn.place(x=270, y=458)

        # forget password Button
        forgetbtn = Button(frame, text="Forgot Password", command=self.forgot_password_window, font=("Arial", 9, "underline"),
                           bg="white", fg="#3498db", bd=0, cursor="hand2",
                           activebackground="#2980b9", activeforeground="white")
        forgetbtn.place(x=15, y=458)

    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)

    def login(self):
        if self.txtuser.get() == "" or self.txtpass.get() == "":
            messagebox.showerror("Error", "all fields are required")
        elif self.txtuser.get() == "kapu" and self.txtpass.get() == "ashu":
            messagebox.showinfo(
                "Success", "Welcome to Library Management System")
        else:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="nish22", database="mydata")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from register where email=%s and password=%s",
                              (self.txtuser.get(), self.txtpass.get()))
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showerror("Error", "Invalid Username or Password")
            else:
                open_main = messagebox.askyesno("YesNo", "Access only admin")
                if open_main > 0:
                    self.root.withdraw()
                    self.new_window = Toplevel()
                    self.app = LibraryManagementSystem(
                        self.new_window, self.root)
                else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()

    # ================================================RESET PASSWORD=================================================================

    def reset_pass(self):
        if self.combo_security_Q.get() == "Select":
            messagebox.showerror(
                "Error", "Select security question", parent=self.root2)
        elif self.txt_security.get() == "":
            messagebox.showerror(
                "Error", "Please enter the answer", parent=self.root2)
        elif self.txt_newpass.get() == "":
            messagebox.showerror(
                "Error", "Please enter the new password", parent=self.root2)
        elif self.txt_confirmpass.get() == "":
            messagebox.showerror(
                "Error", "Please confirm the new password", parent=self.root2)
        elif self.txt_newpass.get() != self.txt_confirmpass.get():
            messagebox.showerror(
                "Error", "Passwords do not match", parent=self.root2)
        else:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="nish22", database="mydata")
            my_cursor = conn.cursor()
            query = (
                "Select * from register where email=%s and securityQ=%s and securityA=%s")
            value = (self.txtuser.get(),
                     self.combo_security_Q.get(), self.txt_security.get())
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showerror(
                    "Error", "Please enter correct answer", parent=self.root2)
            else:
                query = ("update register set password=%s where email=%s")
                value = (self.txt_newpass.get(), self.txtuser.get())
                my_cursor.execute(query, value)
                conn.commit()
                conn.close()
                messagebox.showinfo(
                    "Info", "Your password has been reset, please login with new password", parent=self.root2)
                self.root2.destroy()

    # ==================================================FORGOT PASSWORD WINDOW======================================================

    def forgot_password_window(self):
        if self.txtuser.get() == "":
            messagebox.showerror(
                "Error", "Please enter your email address to reset your password")
        else:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="nish22", database="mydata")
            my_cursor = conn.cursor()
            query = ("Select * from register where email=%s")
            value = (self.txtuser.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()

            if row == None:
                messagebox.showerror(
                    "My Error", "Please enter a valid Username")
            else:
                conn.close()
                self.root2 = Toplevel()
                self.root2.title("Forgot Password")
                self.root2.geometry("400x560+590+140")
                self.root2.resizable(False, False)

                LBL_FONT = ("Arial", 11, "bold")
                LBL_BG = "white"
                LBL_FG = "#2c3e50"
                ENTRY_FONT = ("Arial", 11)
                ACCENT = "#3498db"

                self.root2.configure(bg=LBL_BG)

                # ── Blue header bar ──
                header = Frame(self.root2, bg=ACCENT, height=65)
                header.place(x=0, y=0, relwidth=1)
                Label(header, text="Forgot Password", font=("Arial", 20, "bold"),
                      bg=ACCENT, fg="white").place(relx=0.5, rely=0.5, anchor="center")

                # ── Select Security Question ──
                Label(self.root2, text="Select Security Question", font=LBL_FONT,
                      bg=LBL_BG, fg=LBL_FG).place(x=40, y=90)
                self.combo_security_Q = ttk.Combobox(
                    self.root2, font=("Arial", 11), state="readonly")
                self.combo_security_Q["values"] = (
                    "Select", "Your Date Of Birth", "Your Favourite Book", "Your Pet Name")
                self.combo_security_Q.place(x=40, y=118, width=320, height=32)
                self.combo_security_Q.current(0)

                # ── Security Answer ──
                Label(self.root2, text="Security Answer", font=LBL_FONT,
                      bg=LBL_BG, fg=LBL_FG).place(x=40, y=170)
                self.txt_security = ttk.Entry(self.root2, font=ENTRY_FONT)
                self.txt_security.place(x=40, y=198, width=320, height=32)

                # ── New Password ──
                Label(self.root2, text="New Password", font=LBL_FONT,
                      bg=LBL_BG, fg=LBL_FG).place(x=40, y=250)
                self.txt_newpass = ttk.Entry(
                    self.root2, font=ENTRY_FONT, show="*")
                self.txt_newpass.place(x=40, y=278, width=320, height=32)

                # ── Confirm Password ──
                Label(self.root2, text="Confirm Password", font=LBL_FONT,
                      bg=LBL_BG, fg=LBL_FG).place(x=40, y=330)
                self.txt_confirmpass = ttk.Entry(
                    self.root2, font=ENTRY_FONT, show="*")
                self.txt_confirmpass.place(x=40, y=358, width=320, height=32)

                # ── Reset Button ──
                btn = Button(self.root2, text="RESET PASSWORD",
                             font=("Arial", 11, "bold"),
                             bg=ACCENT, fg="white", bd=0, cursor="hand2",
                             activebackground="#2980b9", activeforeground="white",
                             command=self.reset_pass)
                btn.place(x=100, y=460, width=200, height=42)


class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("1600x900+0+0")

        # ==============================================VARIABLES================================================================
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_securityQ = StringVar()
        self.var_securityA = StringVar()
        self.var_pass = StringVar()
        self.var_confpass = StringVar()

        # ========================================BG IMAGE=======================================================================
        reg_bg = Image.open(r"C:\Users\HP\Documents\LOGin\regBG.jpg")
        reg_bg = reg_bg.resize((1600, 900), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(reg_bg)
        bg_lbl = Label(self.root, image=self.bg)
        bg_lbl.place(x=0, y=0, relwidth=1, relheight=1)

        # ============================LEFT IMAGE=================================================================================
        self.bg1 = ImageTk.PhotoImage(
            file=r"C:\Users\HP\Documents\LOGin\LMS_bg.jpg")
        left_lbl = Label(self.root, image=self.bg1, bd=0)
        left_lbl.place(x=55, y=115, width=450, height=520)

        # ============================MAIN FRAME==================================================================================
        frame = Frame(self.root, bg="white")
        frame.place(x=505, y=115, width=780, height=520)

        # ============================TITLE SECTION===============================================================================
        header_bar = Frame(frame, bg="#1b5e20", height=70)
        header_bar.place(x=0, y=0, relwidth=1)

        register_lbl = Label(header_bar,
                             text="✦  REGISTER HERE  ✦",
                             font=("Georgia", 22, "bold"),
                             fg="white", bg="#1b5e20")
        register_lbl.place(relx=0.5, rely=0.5, anchor="center")

        subtitle_lbl = Label(frame,
                             text="Create your account to get started",
                             font=("Georgia", 9, "italic"),
                             fg="#666666", bg="white")
        subtitle_lbl.place(x=0, y=70, width=780)

        sep = Frame(frame, bg="#2e7d32", height=2)
        sep.place(x=0, y=88, relwidth=1)

        # ====================================LABEL & ENTRY STYLES==============================================================
        LBL_FONT = ("Georgia", 11, "bold")
        ENTRY_FONT = ("Arial", 12)
        LBL_FG = "#1a1a1a"
        LBL_BG = "white"
        ENTRY_W = 290
        ENTRY_H = 30
        COL1_X = 40
        COL2_X = 420

        ROW1_LBL = 100
        ROW1_ENT = 122
        ROW2_LBL = 168
        ROW2_ENT = 190
        ROW3_LBL = 236
        ROW3_ENT = 258
        ROW4_LBL = 304
        ROW4_ENT = 326
        CHK_Y = 374
        BTN_Y = 420

        style = ttk.Style()
        style.configure("Custom.TEntry",
                        fieldbackground="#f9f9f9",
                        bordercolor="#cccccc",
                        lightcolor="#cccccc",
                        darkcolor="#cccccc",
                        padding=4)

        # ---- ROW 1: First Name | Last Name ----
        Label(frame, text="First Name", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL1_X, y=ROW1_LBL)
        self.txt_fname = ttk.Entry(
            frame, textvariable=self.var_fname, font=ENTRY_FONT, style="Custom.TEntry")
        self.txt_fname.place(x=COL1_X, y=ROW1_ENT,
                             width=ENTRY_W, height=ENTRY_H)

        Label(frame, text="Last Name", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL2_X, y=ROW1_LBL)
        self.txt_lname = ttk.Entry(
            frame, textvariable=self.var_lname, font=ENTRY_FONT, style="Custom.TEntry")
        self.txt_lname.place(x=COL2_X, y=ROW1_ENT,
                             width=ENTRY_W, height=ENTRY_H)

        # ---- ROW 2: Contact No. | Email ----
        Label(frame, text="Contact No.", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL1_X, y=ROW2_LBL)
        self.txt_contact = ttk.Entry(
            frame, textvariable=self.var_contact, font=ENTRY_FONT, style="Custom.TEntry")
        self.txt_contact.place(x=COL1_X, y=ROW2_ENT,
                               width=ENTRY_W, height=ENTRY_H)

        Label(frame, text="Email", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL2_X, y=ROW2_LBL)
        self.txt_email = ttk.Entry(
            frame, textvariable=self.var_email, font=ENTRY_FONT, style="Custom.TEntry")
        self.txt_email.place(x=COL2_X, y=ROW2_ENT,
                             width=ENTRY_W, height=ENTRY_H)

        # ---- ROW 3: Security Question | Security Answer ----
        Label(frame, text="Select Security Question", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL1_X, y=ROW3_LBL)
        self.combo_security_Q = ttk.Combobox(
            frame, textvariable=self.var_securityQ, font=("Arial", 11), state="readonly")
        self.combo_security_Q["values"] = (
            "Select", "Your Date Of Birth", "Your Favourite Book", "Your Pet Name")
        self.combo_security_Q.place(
            x=COL1_X, y=ROW3_ENT, width=ENTRY_W, height=ENTRY_H)
        self.combo_security_Q.current(0)

        Label(frame, text="Security Answer", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL2_X, y=ROW3_LBL)
        self.txt_security = ttk.Entry(
            frame, textvariable=self.var_securityA, font=ENTRY_FONT, style="Custom.TEntry")
        self.txt_security.place(x=COL2_X, y=ROW3_ENT,
                                width=ENTRY_W, height=ENTRY_H)

        # ---- ROW 4: Password | Confirm Password ----
        Label(frame, text="Password", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL1_X, y=ROW4_LBL)
        self.txt_pswd = ttk.Entry(
            frame, textvariable=self.var_pass, font=ENTRY_FONT, style="Custom.TEntry", show="*")
        self.txt_pswd.place(x=COL1_X, y=ROW4_ENT,
                            width=ENTRY_W, height=ENTRY_H)

        Label(frame, text="Confirm Password", font=LBL_FONT,
              bg=LBL_BG, fg=LBL_FG).place(x=COL2_X, y=ROW4_LBL)
        self.txt_confirm_pswd = ttk.Entry(
            frame, textvariable=self.var_confpass, font=ENTRY_FONT, style="Custom.TEntry", show="*")
        self.txt_confirm_pswd.place(
            x=COL2_X, y=ROW4_ENT, width=ENTRY_W, height=ENTRY_H)

        # ======================== Checkbutton ===================================================================
        self.var_check = IntVar()
        checkbtn = Checkbutton(
            frame,
            text="  I Agree to the Terms & Conditions",
            variable=self.var_check,
            font=("Georgia", 10, "bold"),
            onvalue=1, offvalue=0,
            bg="white", fg="#333333",
            activebackground="white",
            activeforeground="#2e7d32",
            cursor="hand2",
            selectcolor="white")
        checkbtn.place(x=COL1_X, y=CHK_Y)

        # ===========================Buttons===================================================================
        BTN_W = 200
        BTN_H = 50

        # --- Register Now Button ---
        try:
            img_raw = Image.open(
                r"C:\Users\HP\Documents\LOGin\registerNow.png").convert("RGBA")
            img_raw = img_raw.resize((BTN_W, BTN_H), Image.LANCZOS)
            self.photoimage1 = ImageTk.PhotoImage(img_raw)
            b1 = Button(frame, image=self.photoimage1,
                        borderwidth=0, highlightthickness=0,
                        relief="flat", cursor="hand2",
                        command=self.register_data,
                        bg="white", activebackground="white")
            b1.place(x=COL1_X, y=BTN_Y, width=BTN_W, height=BTN_H)
        except Exception:
            b1 = Button(frame, text="Register Now", command=self.register_data,
                        font=("Georgia", 11, "bold"),
                        bg="#2e7d32", fg="white",
                        borderwidth=0, highlightthickness=0,
                        relief="flat", cursor="hand2",
                        activebackground="#1b5e20", activeforeground="white")
            b1.place(x=COL1_X, y=BTN_Y, width=BTN_W, height=BTN_H)

        # --- Login Button ---
        try:
            img1_raw = Image.open(
                r"C:\Users\HP\Documents\LOGin\login-button.png").convert("RGBA")
            img1_raw = img1_raw.resize((BTN_W, BTN_H), Image.LANCZOS)
            self.photoimage2 = ImageTk.PhotoImage(img1_raw)
            b2 = Button(frame, image=self.photoimage2, command=self.return_login,
                        borderwidth=0, highlightthickness=0,
                        relief="flat", cursor="hand2",
                        bg="white", activebackground="white")
            b2.place(x=COL2_X, y=BTN_Y, width=BTN_W, height=BTN_H)
        except Exception:
            b2 = Button(frame, text="Login",
                        font=("Georgia", 11, "bold"),
                        bg="#1565c0", fg="white", command=self.return_login,
                        borderwidth=0, highlightthickness=0,
                        relief="flat", cursor="hand2",
                        activebackground="#0d47a1", activeforeground="white")
            b2.place(x=COL2_X, y=BTN_Y, width=BTN_W, height=BTN_H)

    # ============================================FUNCTION BUTTONS=============================================

    def register_data(self):
        if self.var_fname.get() == "" or self.var_email.get() == "" or self.var_securityQ.get() == "Select":
            messagebox.showerror("Error", "All fields are required")
        elif self.var_pass.get() != self.var_confpass.get():
            messagebox.showerror(
                "Error", "Passwords do not match! Please re-enter correctly.")
        elif self.var_check.get() == 0:
            messagebox.showerror(
                "Error", "Please agree our terms & conditions")
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost", user="root", password="nish22", database="mydata")
                my_cursor = conn.cursor()
                query = ("select * from register where email = %s")
                value = (self.var_email.get(),)
                my_cursor.execute(query, value)
                row = my_cursor.fetchone()
                if row != None:
                    messagebox.showerror(
                        "Error", "User already exist, please try another email")
                else:
                    my_cursor.execute("insert into register values(%s,%s,%s,%s,%s,%s,%s)", (
                        self.var_fname.get(),
                        self.var_lname.get(),
                        self.var_contact.get(),
                        self.var_email.get(),
                        self.var_securityQ.get(),
                        self.var_securityA.get(),
                        self.var_pass.get()
                    ))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Registration Successful!")
            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error", f"Cannot connect to database:\n{e}")

    def return_login(self):
        self.root.destroy()


class LibraryManagementSystem:
    def __init__(self, root, login_root=None):
        self.root = root
        self.login_root = login_root
        self.root.title("Library Management System")
        self.root.geometry("1550x800+0+0")
        self.root.configure(bg="#f0f4f8")

        # ── colour palette ──────────────────────────────────────────
        BG = "#f0f4f8"
        PANEL_BG = "#ffffff"
        ACCENT = "#2563eb"
        ACCENT_DARK = "#1d4ed8"
        RED = "#ef4444"
        RED_DARK = "#dc2626"
        GREEN = "#16a34a"
        GRAY = "#6b7280"
        BORDER = "#e2e8f0"
        TEXT_DARK = "#1e293b"
        TEXT_MID = "#475569"
        ENTRY_BG = "#f8fafc"
        HDR_BG = "#2563eb"
        HDR_FG = "#ffffff"
        ROW_ALT = "#f1f5f9"
        SEL_BG = "#dbeafe"

        # ── variables ───────────────────────────────────────────────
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

        # ── TITLE BAR ───────────────────────────────────────────────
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

        # ── MAIN CONTENT FRAME ──────────────────────────────────────
        content = Frame(self.root, bg=BG)
        content.pack(fill=BOTH, expand=True, padx=14, pady=10)

        # ── LEFT PANEL  (Membership Info) ───────────────────────────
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
        LBL_FG = TEXT_MID

        def make_entry(parent, row, col_label, col_entry, text, var):
            Label(parent, text=text, bg=PANEL_BG, fg=LBL_FG,
                  font=LBL_FONT, anchor=W).grid(
                row=row, column=col_label, sticky=W, padx=(0, 8), pady=5)
            e = Entry(parent, textvariable=var, font=ENTRY_FONT,
                      bg=ENTRY_BG, fg=TEXT_DARK, relief=FLAT,
                      highlightbackground=BORDER, highlightthickness=1,
                      insertbackground=ACCENT, width=26)
            e.grid(row=row, column=col_entry, sticky=EW, pady=5, padx=(0, 16))
            return e

        # left column
        lblmember = Label(form_frame, text="Member Type", bg=PANEL_BG,
                          fg=LBL_FG, font=LBL_FONT, anchor=W)
        lblmember.grid(row=0, column=0, sticky=W, padx=(0, 8), pady=5)
        comMember = ttk.Combobox(form_frame, textvariable=self.member_var,
                                 font=ENTRY_FONT, width=24, state="readonly")
        comMember["value"] = ("Admin Staff", "Student", "Lecturer")
        comMember.current(0)
        comMember.grid(row=0, column=1, sticky=EW, pady=5, padx=(0, 16))

        make_entry(form_frame, 1, 0, 1, "PRN NO:",    self.prn_var)
        make_entry(form_frame, 2, 0, 1, "ID NO:",     self.id_var)
        make_entry(form_frame, 3, 0, 1, "First Name", self.firstname_var)
        make_entry(form_frame, 4, 0, 1, "Last Name",  self.lastname_var)
        make_entry(form_frame, 5, 0, 1, "Address1",   self.address1_var)
        make_entry(form_frame, 6, 0, 1, "Address2",   self.address2_var)
        make_entry(form_frame, 7, 0, 1, "Post Code",  self.postcode_var)
        make_entry(form_frame, 8, 0, 1, "Mobile",     self.mobile_var)

        # right column
        make_entry(form_frame, 0, 2, 3, "Book ID:",         self.bookid_var)
        make_entry(form_frame, 1, 2, 3, "Book Title:",      self.booktitle_var)
        make_entry(form_frame, 2, 2, 3, "Author Name:",     self.author_var)
        make_entry(form_frame, 3, 2, 3, "Date Borrowed:",
                   self.dateborrowed_var)
        make_entry(form_frame, 4, 2, 3, "Date Due:",        self.datedue_var)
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

        # ── RIGHT PANEL  (Book Details) ─────────────────────────────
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

        listBooks = ["Head First Book", "Learn Python The Hard Way", "Python Programming", "Secrete Rahshy", "Python Cookbook", "Intro to Machine Learning", "Rich Dad Poor Dad", "Think and Grow Rich", "The Psychology of Money", "Ikigai", "Deep Work", "The Power of Your Subconscious Mind", "To Kill a Mockingbird", "1984", "Harry Potter and the Sorcerer's Stone",
                     "The Great Gatsby", "The Catcher in the Rye", "Pride and Prejudice", "Introduction to Algorithms", "Clean Code", "Python Crash Course", "Automate the Boring Stuff with Python", "Head First Java", "Computer Networking: A Top-Down Approach", "Sapiens: A Brief History of Humankind",
                     "Homo Deus", "21 Lessons for the 21st Century", "The Book Thief", "The Kite Runner", "A Thousand Splendid Suns", "The Fault in Our Stars", "Looking for Alaska", "Paper Towns", "The Perks of Being a Wallflower",
                     "Distributed Systems: Concepts and Design", "Computer Networks", "Digital Design and Computer Architecture", "Programming Pearls", "Refactoring", "Working Effectively with Legacy Code", "Soft Skills: The Software Developer's Life Manual", "Clean Architecture", "Site Reliability Engineering", "Designing Data-Intensive Applications"]
        for item in listBooks:
            self.listBox.insert(END, item)

        # ── BUTTON BAR ──────────────────────────────────────────────
        btn_bar = Frame(self.root, bg=PANEL_BG,
                        highlightbackground=BORDER, highlightthickness=1,
                        height=58)
        btn_bar.pack(fill=X, padx=14, pady=(0, 8))
        btn_bar.pack_propagate(False)

        def styled_btn(parent, text, cmd, bg, hover):
            b = Button(parent, text=text, command=cmd,
                       bg=bg, fg="white", relief=FLAT,
                       font=("Segoe UI", 10, "bold"),
                       padx=20, pady=8, cursor="hand2",
                       activebackground=hover, activeforeground="white",
                       bd=0)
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
        styled_btn(btn_bar, "↺  Reset",
                   self.reset,     "#6b7280", "#4b5563")
        styled_btn(btn_bar, "✕  Exit",
                   self.iExit,     "#1e293b", "#0f172a")

        # ── TABLE FRAME ─────────────────────────────────────────────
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
                        background=PANEL_BG,
                        foreground=TEXT_DARK,
                        rowheight=30,
                        fieldbackground=PANEL_BG,
                        font=("Segoe UI", 9),
                        borderwidth=0)
        style.configure("Pro.Treeview.Heading",
                        background=HDR_BG,
                        foreground=HDR_FG,
                        font=("Segoe UI", 9, "bold"),
                        relief=FLAT,
                        padding=6)
        style.map("Pro.Treeview",
                  background=[("selected", SEL_BG)],
                  foreground=[("selected", TEXT_DARK)])

        self.library_table = ttk.Treeview(
            tbl_frame, style="Pro.Treeview",
            column=("membertype", "prnno", "title", "firstname", "lastname",
                    "address1", "address2", "postid", "mobile", "bookid",
                    "booktitle", "author", "dateborrowed", "datedue",
                    "daysonbook", "latereturnfine", "dateoverdue", "finalprice"),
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

    # ── METHODS ────────────────────────────────────────────────────

    def SelectBook(self, event=""):
        if not self.listBox.curselection():
            return
        value = self.listBox.get(self.listBox.curselection())
        if value == "Head First Book":
            self.bookid_var.set("BKID5454")
            self.booktitle_var.set("Python Manual")
            self.author_var.set("Paul Berry")
            d1 = datetime.datetime.today()
            d2 = datetime.timedelta(days=15)
            d3 = d1 + d2
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(d3.date())
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set("Rs.788")

        elif value == "Learn Python The Hard Way":
            self.bookid_var.set("BKID8796")
            self.booktitle_var.set("Basics of Python")
            self.author_var.set("ZED A.SHAW")
            d1 = datetime.datetime.today()
            d2 = datetime.timedelta(days=15)
            d3 = d1 + d2
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(d3.date())
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set("Rs.725")

        elif value == "Python Programming":
            self.bookid_var.set("BKID1245")
            self.booktitle_var.set("Introduction to python CS")
            self.author_var.set("John Zhelle")
            d1 = datetime.datetime.today()
            d2 = datetime.timedelta(days=15)
            d3 = d1 + d2
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(d3.date())
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set("Rs.500")

        elif value == "Secrete Rahshy":
            self.bookid_var.set("BKID2000")
            self.booktitle_var.set("Basic of Python")
            self.author_var.set("Ref.Kapil Kamble")
            d1 = datetime.datetime.today()
            d2 = datetime.timedelta(days=15)
            d3 = d1 + d2
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(d3.date())
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set("Rs.289")

        elif value == "Python Cookbook":
            self.bookid_var.set("BKID8796")
            self.booktitle_var.set("Basic of Python")
            self.author_var.set("Ref.Kapil Kamble")
            d1 = datetime.datetime.today()
            d2 = datetime.timedelta(days=15)
            d3 = d1 + d2
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(d3.date())
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set("Rs.354")

        elif value == "Intro to Machine Learning":
            self.bookid_var.set("BKID9994")
            self.booktitle_var.set("Introduction to ML")
            self.author_var.set("Sarah Guaido")
            d1 = datetime.datetime.today()
            d2 = datetime.timedelta(days=15)
            d3 = d1 + d2
            self.dateborrowed_var.set(str(d1.date()))
            self.datedue_var.set(d3.date())
            self.daysonbook_var.set("15")
            self.lateratefine_var.set("Rs.25")
            self.dateoverdue_var.set("NO")
            self.finalprice_var.set("Rs.725")

    def add_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root",
                password="nish22", database="mydata")
            my_cursor = conn.cursor()
            my_cursor.execute(
                "INSERT INTO library(Member, PRN_NO, ID, FirstName, LastName, Address1, Address2, Post_ID, Mobile, BookId, BookTitle, Author, DateBorrowed, DateDue, DaysOfBook, LateReturnFine, DateOverDue, FinalPrice) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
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
            self.fetch_data()
            conn.close()
            messagebox.showinfo(
                "Success", "Member has been inserted successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root",
                password="nish22", database="mydata")
            my_cursor = conn.cursor()
            my_cursor.execute(
                "update library set Member=%s, ID=%s, FirstName=%s, LastName=%s, Address1=%s, Address2=%s, Post_ID=%s, Mobile=%s, BookId=%s, BookTitle=%s, Author=%s, DateBorrowed=%s, DateDue=%s, DaysOfBook=%s, LateReturnFine=%s, DateOverDue=%s, FinalPrice=%s where PRN_NO=%s",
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
            self.fetch_data()
            self.reset()
            conn.close()
            messagebox.showinfo("Success", "Member has been Updated")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root",
                password="nish22", database="mydata")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from library")
            rows = my_cursor.fetchall()
            if len(rows) != 0:
                self.library_table.delete(*self.library_table.get_children())
                for idx, i in enumerate(rows):
                    tag = "evenrow" if idx % 2 == 0 else "oddrow"
                    self.library_table.insert("", END, values=i, tags=(tag,))
                conn.commit()
            conn.close()
        except Exception as e:
            messagebox.showerror("Fetch Error", str(e))

    def get_cursor(self, event=""):
        cursor_row = self.library_table.focus()
        content = self.library_table.item(cursor_row)
        row = content['values']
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
        self.txtBox.insert(END, "Member Type:\t" +
                           self.member_var.get() + "\n")
        self.txtBox.insert(END, "PNR No:\t\t" + self.prn_var.get() + "\n")
        self.txtBox.insert(END, "ID No:\t\t" + self.id_var.get() + "\n")
        self.txtBox.insert(END, "FirstName:\t" +
                           self.firstname_var.get() + "\n")
        self.txtBox.insert(END, "LastName:\t" + self.lastname_var.get() + "\n")
        self.txtBox.insert(END, "Address1:\t" + self.address1_var.get() + "\n")
        self.txtBox.insert(END, "Address2:\t" + self.address2_var.get() + "\n")
        self.txtBox.insert(END, "Post Code:\t" +
                           self.postcode_var.get() + "\n")
        self.txtBox.insert(END, "Mobile No:\t" + self.mobile_var.get() + "\n")
        self.txtBox.insert(END, "Book ID:\t\t" + self.bookid_var.get() + "\n")
        self.txtBox.insert(END, "Book Title:\t" +
                           self.booktitle_var.get() + "\n")
        self.txtBox.insert(END, "Author:\t\t" + self.author_var.get() + "\n")
        self.txtBox.insert(END, "DateBorrowed:\t" +
                           self.dateborrowed_var.get() + "\n")
        self.txtBox.insert(END, "DateDue:\t\t" + self.datedue_var.get() + "\n")
        self.txtBox.insert(END, "DaysOnBook:\t" +
                           self.daysonbook_var.get() + "\n")
        self.txtBox.insert(END, "LateRateFine:\t" +
                           self.lateratefine_var.get() + "\n")
        self.txtBox.insert(END, "DateOverDue:\t" +
                           self.dateoverdue_var.get() + "\n")
        self.txtBox.insert(END, "FinalPrice:\t" +
                           self.finalprice_var.get() + "\n")

    def reset(self):
        self.member_var.set("")
        self.prn_var.set("")
        self.id_var.set("")
        self.firstname_var.set("")
        self.lastname_var.set("")
        self.address1_var.set("")
        self.address2_var.set("")
        self.postcode_var.set("")
        self.mobile_var.set("")
        self.bookid_var.set("")
        self.booktitle_var.set("")
        self.author_var.set("")
        self.dateborrowed_var.set("")
        self.datedue_var.set("")
        self.daysonbook_var.set("")
        self.lateratefine_var.set("")
        self.dateoverdue_var.set("")
        self.finalprice_var.set("")
        self.txtBox.delete("1.0", END)

    def iExit(self):
        answer = tkinter.messagebox.askyesno(
            "Library Management System", "Do you want to exit")
        if answer:
            self.root.destroy()
            if self.login_root is not None:
                try:
                    self.login_root.destroy()
                except Exception:
                    pass

    def delete(self):
        if self.prn_var.get() == "" or self.id_var.get() == "":
            messagebox.showerror("Error", "First select the Member")
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost", user="root",
                    password="nish22", database="mydata")
                my_cursor = conn.cursor()
                query = "delete from library where PRN_NO=%s"
                value = (self.prn_var.get(),)
                my_cursor.execute(query, value)
                conn.commit()
                self.fetch_data()
                self.reset()
                conn.close()
                messagebox.showinfo("Success", "Member has been Deleted")
            except Exception as e:
                messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    main()
