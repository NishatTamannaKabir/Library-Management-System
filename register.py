from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector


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
            b2 = Button(frame, image=self.photoimage2,
                        borderwidth=0, highlightthickness=0,
                        relief="flat", cursor="hand2",
                        bg="white", activebackground="white")
            b2.place(x=COL2_X, y=BTN_Y, width=BTN_W, height=BTN_H)
        except Exception:
            b2 = Button(frame, text="Login",
                        font=("Georgia", 11, "bold"),
                        bg="#1565c0", fg="white",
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


if __name__ == "__main__":
    root = Tk()
    app = Register(root)
    root.mainloop()
