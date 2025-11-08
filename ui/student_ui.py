from tkinter import *
from tkinter import ttk
from tkinter.messagebox import showerror, askyesno, showinfo
from bl.student_bl import save_student , save_teacher , get_student , remove_student , edit_student , login_btn_form


def teacher_login_form():
    
    def login_btn():
        
        username = username_var.get()
        password = user_password_var.get()

        result = login_btn_form(username , password )

        if not result["success"]:

            err_msg = []
            
            for title, msg in result["errormsg"].items():
                err_msg.append(f"{title} Error : {msg}")

            showerror("Error!!!", "\n".join(err_msg))
        else :

            showinfo ("Success" , f" Hello and Welcome {username}!")

            form.withdraw ()
            login_form()
            form.deiconify()


    def register_btn_form():

        form.withdraw()
        teacher_entry_form()
        form.deiconify()

    form = Tk() 

# region login form config
    
    form.title("Login Form")
    form.resizable(width=False, height=False)
    form.configure(bg="white")
    window_height = 500
    window_width = 450
    x_cordinate = int((form.winfo_screenwidth()/2) - (window_width/2))
    y_cordinate = int((form.winfo_screenheight()/2) - (window_height/2))
    form.geometry(
        f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")
    photo = PhotoImage(file=r"resources/login.png")
    form.iconphoto(False, photo)

    # endregion


    # region frame

    header = Frame(
        master=form,
        height=45,
        bg="#9EDBEB",
        highlightthickness=1,
        highlightbackground="#169ABD"
    )
    header.pack(side=TOP, fill=X)
    header.propagate(False)

    footer = Frame(
        master=form,
        height=80,
        bg="#9EDBEB",
        highlightthickness=1,
        highlightbackground="#169ABD"
    )
    footer.pack(side=BOTTOM, fill=X)
    footer.propagate(False)


    body = Frame(
        master=form,
        height=80,
        bg="white",
    )
    body.pack(fill=BOTH, expand=True, padx=10, pady=10)
    body.propagate(False)

    # endregion


    # region header config

    title_photo = PhotoImage(file=r"resources/login_photo.png")

    Label(
        master=header,
        text="Welcome",
        font=("Times", 25, "bold"),
        bg="#9EDBEB",
        fg="black",
        image=title_photo,
        compound=LEFT
    ).pack(padx=(50,50))

    # endregion

    # region body config

    Label(
        master=body,
        text="User Name:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(20, 0) ,padx=(10))

    username_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        textvariable=username_var
    ).pack(side=TOP, fill=X)



    Label(
        master=body,
        text="Password:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(30, 0) ,padx=(10))

    user_password_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        show="*",
        textvariable=user_password_var
    ).pack(side=TOP, fill=X)

    # endregion
    

    # region footer config

    Label(
        master=footer,
        text="If you don't have any account : ",
        font=("Times",12, "bold"),
        bg="#9EDBEB",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(20, 0) ,padx=(10))

    # endregion


    # region Button

    login_img = PhotoImage(file=r"resources/login1.png")

    Button(
        master=body,
        text="Login",
        font=("Times",15, "bold"),
        bg="#2F4A54",
        fg="white",
        padx=10,
        pady=10,
        image=login_img,
        compound=LEFT,
        command=login_btn
    ).pack(side=BOTTOM, padx=(0,0))


    register_photo = PhotoImage(file=r"resources/plus.png")

    Button(
        master=footer,
        text="Register",
        font=("Times",15, "bold"),
        bg="#2F4A54",
        fg="white",
        padx=15,
        pady=10,
        image=register_photo,
        compound=LEFT,
        command=register_btn_form
    ).pack(side=BOTTOM, padx=(0,0))

    # endregion


    form.mainloop()

# region eataentry config
    
def teacher_entry_form():
        
    def back_btn():
        form.quit()
        form.destroy()

    def register_btn():
        
        first_name = first_name_var.get()
        last_name = last_name_var.get()
        user_name = user_name_var.get()
        password = password_var.get()
        email = email_var.get()

        #TODO

        result = save_teacher(first_name , last_name , user_name , password, email)

        if not result["success"]:

            if "first_name" in result["errormsg"]:
                first_name_var.set("")

            if "last_name" in result["errormsg"]:
                last_name_var.set("")

            if "user_name" in result["errormsg"]:
                user_name_var.set("")
            
            if "password" in result["errormsg"]:
                password_var.set("")

            if "email" in result["errormsg"]:
                email_var.set("")
        
            err_msg = []
            for title, msg in result["errormsg"].items():
                err_msg.append(f"{title} Error : {msg}")

            showerror("Error!!!", "\n".join(err_msg))
            
        else:
            showinfo("Success!!!", "Done successfully!!!")
            form.withdraw()
            back_btn()

# endregion
        

    form = Toplevel()

    # region register form config
    
    form.title("Register form")
    form.resizable(width=False, height=False)
    form.configure(bg="white")
    window_height = 700
    window_width = 500
    x_cordinate = int((form.winfo_screenwidth()/2) - (window_width/2))
    y_cordinate = int((form.winfo_screenheight()/2) - (window_height/2))
    form.geometry(
        f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")
    photo = PhotoImage(file=r"resources/login.png")
    form.iconphoto(False, photo)
    # endregion


    #region frame

    header = Frame(
        master=form,
        height=45,
        bg="#9EDBEB",
        highlightthickness=1,
        highlightbackground="#169ABD"
    )
    header.pack(side=TOP, fill=X)
    header.propagate(False)

    footer = Frame(
        master=form,
        height=130,
        bg="#9EDBEB",
        highlightthickness=1,
        highlightbackground="#169ABD"
    )
    footer.pack(side=BOTTOM, fill=X)
    footer.propagate(False)

    # body = LabelFrame(
    body = Frame(
        master=form,
        height=30,
        bg="white",
    )
    body.pack(fill=BOTH, expand=True, padx=40, pady=40)
    body.propagate(False)

    # endregion


    # region header config

    title_photo = PhotoImage(file=r"resources/login_photo.png")
    Label(
        master=header,
        text="Register form",
        font=("Times", 25, "bold"),
        bg="#9EDBEB",
        fg="black",
        image=title_photo,
        compound=LEFT
    ).pack(padx=(50,50))

# endregion
 

    # region body config


    Label(
        master=body,
        text="FirstName:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(20, 0) ,padx=(10))
    
    first_name_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        textvariable=first_name_var
    ).pack(side=TOP, fill=X)

    Label(
        master=body,
        text="LastName:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(20, 0) ,padx=(10))

    last_name_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        textvariable=last_name_var
    ).pack(side=TOP, fill=X)


    Label(
        master=body,
        text="UserName:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(30, 0) ,padx=(10))

    user_name_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        textvariable=user_name_var
    ).pack(side=TOP, fill=X)


    Label(
        master=body,
        text="Password:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(30, 0) ,padx=(10))

    password_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        show="*",
        textvariable=password_var
    ).pack(side=TOP, fill=X)


    Label(
        master=body,
        text="Email:",
        font=("Times",15, "bold"),
        bg="white",
        anchor=W,
    ).pack(side=TOP , fill=X , pady=(30, 0) ,padx=(10))

    email_var = StringVar()

    Entry(
        master=body,
        font=("Arial", 14 , "normal"),
        bd=2,
        bg="#95B3BE",
        textvariable=email_var
    ).pack(side=TOP, fill=X)

# endregion   


    #region footer config

    register_photo = PhotoImage(file=r"resources/register.png")

    Button(
        master=footer,
        text="Register",
        font=("Times",15, "bold"),
        bg="#2F4A54",
        fg="white",
        padx=15,
        pady=10,
        image=register_photo,
        compound=LEFT,
        command=register_btn
    ).pack(side=TOP)

    
    back_photo = PhotoImage(file=r"resources/back.png")

    Button(
        master=footer,
        text="Back",
        font=("Times",15, "bold"),
        bg="#2F4A54",
        fg="white",
        padx=10,
        pady=10,
        image=back_photo,
        compound=LEFT,
        command=back_btn
    ).pack(side=BOTTOM)

#endregion    

    mainloop()

    #region login config

def login_form():

    def form_onload():
        result = get_student("name", "family", "phone", "gender" , "age" , "ncode" , "email")

        if result["success"]:
            return result["returndata"]

        else:

            err_msg = []
            for title, msg in result["errormsg"].items():
                err_msg.append(f"{title} Error : {msg}")

            showerror("Error!!!", "\n".join(err_msg))
            return []

    def add_btn_onclick():

        form.withdraw()
        student_dataentry_form(student_grid)
        form.deiconify()

    def edit_btn_onclick():

        selected_items = student_grid.selection()

        if not selected_items:
            showerror("Error" , "Please chose a student !")
            return
        elif len (selected_items) > 1 :
            showerror("Error" , "Please Select only one student !")
        
        else :

            form.withdraw()
            student_editing_form(student_grid)
            form.deiconify()

    def delete_btn_onclick():

        selected_items = student_grid.selection()

        if not selected_items:
            showerror("Error!!!", "pls chose a student :(")
            return

        for row_id in selected_items:
            name, family, gender, phone , age , ncode , email = student_grid.item(row_id, "values")

            if askyesno("Question", f"name={name}\nfamily={family}\ngender={gender}\nphone={phone}\n age={age}\nncode={ncode}\nemail={email}\n\nAre you sure to remove this student?"):

                result = remove_student(phone)

                if not result["success"]:
                    msg = []

                    for title, msg in result["errormsg"].items():
                        msg.append(f"{title} Error : {msg}")

                    showerror("Error", "\n".join(msg))
                else:
                    student_grid.delete(row_id)
                    showinfo("Success" , "Student Removed!" )

    def logout_btn_onclick():
        
        form.quit ()
        form.destroy ()

    student_list = form_onload()


    form = Toplevel()

    # region form config
    form.title("Students form")
    # form.geometry("600x600")
    form.resizable(width=False, height=False)
    form.configure(bg="white")
    window_height = 700
    window_width = 900
    x_cordinate = int((form.winfo_screenwidth()/2) - (window_width/2))
    y_cordinate = int((form.winfo_screenheight()/2) - (window_height/2))
    form.geometry(
        f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")


    # region frame

    header = Frame(
        master=form,
        height=80,
        bg="#f1f1f1",
        highlightthickness=1,
        highlightbackground="#bdbdbd"
    )
    header.pack(side=TOP, fill=X)
    header.propagate(False)

    footer = Frame(
        master=form,
        height=80,
        bg="#f1f1f1",
        highlightthickness=1,
        highlightbackground="#bdbdbd"
    )
    footer.pack(side=BOTTOM, fill=X)
    footer.propagate(False)

    # body = LabelFrame(
    body = Frame(
        master=form,
        # text="student list,
        height=80,
        bg="white",
    )
    body.pack(fill=BOTH, expand=True, padx=10, pady=10)
    body.propagate(False)

    # endregion

    # region header config

    title_photo = PhotoImage(file=r"resources/studentform.png")

    Label(
        master=header,
        text="  Students form",
        font=("Ways", 10, "bold"),
        bg="#f1f1f1",
        fg="black",
        image=title_photo,
        compound=LEFT
    ).pack(side=LEFT, padx=(10, 0))

    # endregion

    # region Button

    logout_img = PhotoImage(file=r"resources/logout.png")

    Button(
        master=footer,
        text="Logout!",
        font=("Ways", 11, "bold"),
        bg="#00008B",
        fg="white",
        padx=10,
        pady=9,
        image=logout_img,
        compound="left",
        command=logout_btn_onclick
    ).pack(side=LEFT, padx=(10,0))

    add_img = PhotoImage(file=r"resources/add-user.png.")

    Button(
        master=footer,
        text="ADD!",
        font=("Ways", 11, "bold"),
        bg="#ADD8E6",
        fg="black",
        padx=10,
        pady=10,
        image=add_img,
        compound="left",
        command=add_btn_onclick
    ).pack(side=RIGHT, padx=(0, 10))

    edit_img = PhotoImage(file=r"resources/pen.png")

    Button(
        master=footer,
        text="Edit!",
        font=("Ways", 11, "bold"),
        bg="#7FFFD4",
        fg="black",
        padx=10,
        pady=10,
        image=edit_img,
        compound="left",
        command=edit_btn_onclick
    ).pack(side=RIGHT, padx=(0, 10))

    delete_img = PhotoImage(file=r"resources/delete.png")

    Button(
        master=footer,
        text="Delete!",
        font=("Ways", 11, "bold"),
        bg="#00FFFF",
        fg="Black",
        padx=10,
        pady=10,
        image=delete_img,
        compound="left",
        command=delete_btn_onclick
    ).pack(side=RIGHT, padx=(0, 10))

    # endregion

    # region grid

    scrollbar = ttk.Scrollbar(master=body, orient="vertical")
    scrollbar.pack(side=RIGHT, fill=Y)

    style = ttk.Style(form)
    style.theme_use("clam")
    style.configure("Treeview.Heading", background="#223140", foreground="white")

    student_grid = ttk.Treeview(
        master=body,
        columns=('name', 'family', 'gender', 'phone' , 'age' , 'ncode' ,'email'),
        show='headings'
    )
    student_grid.heading('name', text='First Name')
    student_grid.heading('family', text='Last Name')
    student_grid.heading('gender', text='Gender')
    student_grid.heading('phone', text='Phone number')
    student_grid.heading('age', text='Age')
    student_grid.heading('ncode', text='Ncode')
    student_grid.heading('email', text='Email')
    column_width = student_grid.winfo_width()
    student_grid.column(column="name", anchor=CENTER, width=column_width)
    student_grid.column(column="family", anchor=CENTER, width=column_width)
    student_grid.column(column="gender", anchor=CENTER, width=column_width)
    student_grid.column(column="phone", anchor=CENTER, width=column_width)
    student_grid.column(column="age", anchor=CENTER, width=column_width)
    student_grid.column(column="ncode", anchor=CENTER, width=column_width)
    student_grid.column(column="email", anchor=CENTER, width=column_width)
    student_grid.pack(fill=BOTH, expand=True)

    student_grid.configure(yscrollcommand=scrollbar.set)
    scrollbar["command"] = student_grid.yview

    for student in student_list:
        student_grid.insert("", END, values=(
            student["name"], student["family"], student["gender"], student["phone"], student["age"], student['ncode'], student['email']))
    # endregion

    form.mainloop()


def student_dataentry_form(student_grid):

    def save_btn_onclick():
        name = first_name_var.get()
        family = last_name_var.get()
        phone = phone_var.get()
        age = age_var.get()
        ncode = national_code_var.get()
        email = email_var.get()

        match gender_var.get():
            case 0:
                gender = "female"
            case 1:
                gender = "male"
            case 2:
                gender = "other"
            case _:
                gender = ""

        # TODO

        result = save_student(name, family, gender, phone , age , ncode , email)

        if not result["success"]:

            if "name" in result["errormsg"]:
                first_name_var.set("")

            if "family" in result["errormsg"]:
                last_name_var.set("")

            if "phone" in result["errormsg"]:
                phone_var.set("")

            if "age" in result["errormsg"]:
                age_var.set("")

            if "ncode" in result["errormsg"]:
                national_code_var.set("")

            if "gender" in result["errormsg"]:
                gender_var.set("")

            if "email" in result["errormsg"]:
                email_var.set("")

            err_msg = []
            for title, msg in result["errormsg"].items():
                err_msg.append(f"{title} Error : {msg}")

            showerror("Error!!!", "\n".join(err_msg))

        else:
            student_grid.insert("", END, values=(name, family, gender, phone , age , ncode , email))
            showinfo("Success!!!", "Done successfully!!!")
            back_btn_onclick()

    def back_btn_onclick():
        form.quit()
        form.destroy()

    form = Toplevel()

    # region form config
    form.title("Student data Entry form")
    # form.geometry("600x600")
    form.resizable(width=False, height=False)
    form.configure(bg="white")
    window_height = 680
    window_width = 700
    x_cordinate = int((form.winfo_screenwidth()/2) - (window_width/2))
    y_cordinate = int((form.winfo_screenheight()/2) - (window_height/2))
    form.geometry(
        f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")

    # endregion

    # region frame

    header = Frame(
        master=form,
        height=80,
        bg="#f1f1f1",
        highlightthickness=1,
        highlightbackground="#bdbdbd"
    )
    header.pack(side=TOP, fill=X)
    header.propagate(False)

    footer = Frame(
        master=form,
        height=80,
        bg="#f1f1f1",
        highlightthickness=1,
        highlightbackground="#bdbdbd"
    )
    footer.pack(side=BOTTOM, fill=X)
    footer.propagate(False)

    body = LabelFrame(
        master=form,
        text=" Student info ",
        font=("Ways", 10, "bold"),
        height=80,
        bg="white",
    )
    body.pack(fill=BOTH, expand=True, padx=10, pady=10)
    body.propagate(False)

    # endregion

    # region header config

    title_photo = PhotoImage(file=r"resources/Login.png")

    Label(
        master=header,
        text="  Student data Entry form",
        font=("Ways", 11, "bold"),
        bg="#f1f1f1",
        fg="black",
        image=title_photo,
        compound=LEFT
    ).pack(side=LEFT, padx=(10, 0))

    # endregion

    # region Button

    back_img = PhotoImage(file=r"resources/back.png")

    Button(
        master=footer,
        text="Back!",
        font=("Ways", 11, "bold"),
        bg="#00008B",
        fg="white",
        padx=11,
        pady=9,
        image=back_img,
        compound="left",
        command=back_btn_onclick
    ).pack(side=LEFT, padx=(10, 0))

    save_img = PhotoImage(file=r"resources/save.png")

    Button(
        master=footer,
        text="Save!",
        font=("Ways", 11, "bold"),
        bg="#7FFFD4",
        fg="Black",
        padx=10,
        pady=10,
        image=save_img,
        compound="left",
        command=save_btn_onclick
    ).pack(side=RIGHT, padx=(0, 10))

    # endregion

    first_name_var = StringVar()

    Label(
        master=body,
        text="First name : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=first_name_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion

    # region lastname
    Label(
        master=body,
        text="Last name : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    last_name_var = StringVar()

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=last_name_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion

    # region Phone
    Label(
        master=body,
        text="Phone : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    phone_var = StringVar()

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=phone_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion

    # region Gender
    Label(
        master=body,
        text="Gender : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    gender_var = IntVar()
    gender_var.set(3)

    Radiobutton(
        master=body,
        text="Male",
        variable=gender_var,
        value=1,
        bg="white",
        highlightbackground="white",
        anchor=W
    ).pack(side=TOP, fill=X, padx=10)

    Radiobutton(
        master=body,
        text="Female",
        variable=gender_var,
        value=0,
        bg="white",
        highlightbackground="white",
        anchor=W
    ).pack(side=TOP, fill=X, padx=10)

    Radiobutton(
        master=body,
        text="Other",
        variable=gender_var,
        value=2,
        bg="white",
        highlightbackground="white",
        anchor=W
    ).pack(side=TOP, fill=X, padx=10)

    # endregion

    # region lastname
    Label(
        master=body,
        text="Age : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    age_var = StringVar()

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=age_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion


    # region lastname
    Label(
        master=body,
        text="National code : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    national_code_var = StringVar()

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=national_code_var
    ).pack(side=TOP, fill=X, padx=10)


    # region lastname
    Label(
        master=body,
        text="Email : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    email_var = StringVar()

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=email_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion


    # endregion
    form.mainloop()


def student_editing_form(student_grid):

    def save_btn_onclick():

        new_name = first_name_var.get()
        new_family = last_name_var.get()
        phone = phone_var.get()
        new_age = age_var.get()
        ncode = national_code_var.get()
        new_email = email_var.get()

        match gender_var.get():
            case 0:
                new_gender = "female"
            case 1:
                new_gender = "male"
            case 2:
                new_gender = "other"
            case _:
                new_gender = ""


        # TODO ui validation


        result = edit_student(phone, new_name, new_family, new_gender , new_age , ncode , new_email)

        if not result["success"]:

            if "name" in result["errormsg"]:
                first_name_var.set("")

            if "family" in result["errormsg"]:
                last_name_var.set("")

            if "phone" in result["errormsg"]:
                phone_var.set("")

            if "gender" in result["errormsg"]:
                gender_var.set("")

            if "age" in result["errormsg"]:
                age_var.set("")

            if "ncode" in result["errormsg"]:
                national_code_var.set("")   

            if "email" in result["errormsg"]:
                email_var.set("") 


            err_msg = []
            for title, msg in result["errormsg"].items():
                err_msg.append(f"{title} Error : {msg}")

            showerror("Error!!!", "\n".join(err_msg))

        else:
            student_grid.item(student_grid.selection()[
                              0], values=(new_name, new_family, new_gender, phone, new_age , ncode , new_email))
            showinfo("Success!!!", "Done successfully!!!")
            back_btn_onclick()

    def back_btn_onclick():
        form.quit()
        form.destroy()

    name, family, gende_str, phone ,age , ncode , email  = student_grid.item(
        student_grid.selection()[0], "values")

    match gende_str:
        case "female":
            gender = 0
        case "male":
            gender = 1
        case _:
            gender = 2

    form = Toplevel()

    # region form config
    form.title("Student data Entry form")
    form.resizable(width=False, height=False)
    form.configure(bg="white")
    window_height = 680
    window_width = 700
    x_cordinate = int((form.winfo_screenwidth()/2) - (window_width/2))
    y_cordinate = int((form.winfo_screenheight()/2) - (window_height/2))
    form.geometry(
        f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")

    # endregion

    # region frame

    header = Frame(
        master=form,
        height=80,
        bg="#f1f1f1",
        highlightthickness=1,
        highlightbackground="#bdbdbd"
    )
    header.pack(side=TOP, fill=X)
    header.propagate(False)

    footer = Frame(
        master=form,
        height=80,
        bg="#f1f1f1",
        highlightthickness=1,
        highlightbackground="#bdbdbd"
    )
    footer.pack(side=BOTTOM, fill=X)
    footer.propagate(False)

    body = LabelFrame(
        master=form,
        text=" Student info ",
        font=("Ways", 10, "bold"),
        height=80,
        bg="white",
    )
    body.pack(fill=BOTH, expand=True, padx=10, pady=10)
    body.propagate(False)

    # endregion

    # region header config

    title_photo = PhotoImage(file=r"resources/login.png")

    Label(
        master=header,
        text="  Student editing form",
        font=("Ways", 11, "bold"),
        bg="#f1f1f1",
        fg="black",
        image=title_photo,
        compound=LEFT
    ).pack(side=LEFT, padx=(10, 0))

    # endregion

    # region Button

    back_img = PhotoImage(file=r"resources/back.png")

    Button(
        master=footer,
        text="Back!",
        font=("Ways", 11, "bold"),
        bg="#00008B",
        fg="white",
        padx=11,
        pady=9,
        image=back_img,
        compound="left",
        command=back_btn_onclick
    ).pack(side=LEFT, padx=(10, 0))

    save_img = PhotoImage(file=r"resources/save.png")

    Button(
        master=footer,
        text="Save!",
        font=("Ways", 11, "bold"),
        bg="#7FFFD4",
        fg="Black",
        padx=10,
        pady=10,
        image=save_img,
        compound="left",
        command=save_btn_onclick
    ).pack(side=RIGHT, padx=(0, 10))

    # endregion

    # region firstname
    first_name_var = StringVar(value=name)

    Label(
        master=body,
        text="First name : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=first_name_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion

    # region lastname
    Label(
        master=body,
        text="Last name : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    last_name_var = StringVar(value=family)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=last_name_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion

    # region Phone
    Label(
        master=body,
        text="Phone : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    phone_var = StringVar(value=phone)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=phone_var,
        state=DISABLED
    ).pack(side=TOP, fill=X, padx=10)
    # endregion

    # region Gender
    Label(
        master=body,
        text="Gender : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    gender_var = IntVar(value=gender)

    Radiobutton(
        master=body,
        text="Male",
        variable=gender_var,
        value=1,
        bg="white",
        highlightbackground="white",
        anchor=W
    ).pack(side=TOP, fill=X, padx=10)

    Radiobutton(
        master=body,
        text="Female",
        variable=gender_var,
        value=0,
        bg="white",
        highlightbackground="white",
        anchor=W
    ).pack(side=TOP, fill=X, padx=10)

    Radiobutton(
        master=body,
        text="Other",
        variable=gender_var,
        value=2,
        bg="white",
        highlightbackground="white",
        anchor=W
    ).pack(side=TOP, fill=X, padx=10)

    # endregion

    # region lastname
    Label(
        master=body,
        text="Age : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    age_var = StringVar(value=age)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=age_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion


    # region lastname
    Label(
        master=body,
        text="National code : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    national_code_var = StringVar(value=ncode)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=national_code_var,
        state=DISABLED
    ).pack(side=TOP, fill=X, padx=10)


    # region lastname
    Label(
        master=body,
        text="Email : ",
        font=("nexa", 9, "bold"),
        bg="white",
        anchor=W
    ).pack(side=TOP, fill=X, pady=(10, 0), padx=10)

    email_var = StringVar(value=email)

    Entry(
        master=body,
        font=("nexa", 14, "normal"),
        bd=1,
        bg="#95B3BE",
        textvariable=email_var
    ).pack(side=TOP, fill=X, padx=10)
    # endregion


    # endregion
    form.mainloop()

#endreion