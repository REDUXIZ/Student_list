from dal.source_management import load_data, save_data

#file path
file_path = r"file/teacher.txt"
file_data = r"file/data.txt"

def save_teacher(first_name ,last_name , user_name, password, email):

    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}

    # region validation
    if not first_name.strip():
        function_res["errormsg"]["first_name"] = "First name is empty!!!"
    if not first_name.isalpha():
        function_res["errormsg"]["first_name"] = "Please enter only alphabetical characters for your name!!!"

    if not last_name.strip():
        function_res["errormsg"]["last_name"] = "Last name is empty!!!"
    if not last_name.isalpha():
        function_res["errormsg"]["last_name"] = "Please enter only alphabetical characters for your last_name!!!"

    if not user_name.strip():
        function_res["errormsg"]["user_name"] = "User name is empty!!!"

    else:
        result = load_data(file_path=file_path)

        if result["success"]:
            teacher_list = convert_strlist_to_dictlist(result["returndata"])

            for teacher in teacher_list:
                if teacher["user_name"] == user_name:
                    function_res["errormsg"]["user_name"] = f"{user_name} exists!!!"
                    break

        else:
            function_res["errormsg"]["DatasourceError"] = "File error!!!"

    if not password.strip():
        function_res["errormsg"]["password"] = "password is empty!!!"

    if not email.strip():
        function_res["errormsg"]["email"] = "email is empty!!!"

    else:
        result = load_data(file_path=file_path)

        if result["success"]:
            teacher_list = convert_strlist_to_dictlist(result["returndata"])

            for teacher in teacher_list:
                if teacher["email"] == email:
                    function_res["errormsg"]["email"] = f"{email} exists!!!"
                    break
        else:
            function_res["errormsg"]["DatasourceError"] = "File error!!!"

        
    if function_res["errormsg"]:
        function_res["success"] = False
        return function_res
    if function_res["errormsg"]:
        function_res["success"] = False
        return function_res

    teacher = {
        "first_name": first_name,
        "last_name": last_name,
        "user_name": user_name,
        "password": password,
        "email":email
    }

    result = save_data(
        file_path=file_path,
        data=f"{teacher}\n",
        mode="a"
    )

    if result["success"]:
        function_res["success"] = True
        function_res["successmsg"]["success"] = "Success message!!!"
        return function_res

    else:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res


def convert_strlist_to_dictlist(data: list[str]) -> map:
    return map(lambda i: eval(i.strip()), data)


def convert_dictlist_to_strlist(data: list[dict]) -> map:
    return map(lambda i: f"{i}\n", data)


def save_student(name, family, gender, phone , age , ncode , email):

    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}

    # region validation
    if not name.strip():
        function_res["errormsg"]["name"] = "Name is empty!!!"
    if not name.isalpha():
        function_res["errormsg"]["name"] = "Please enter only alphabetical characters for your name!!!"

    if not family.strip():
        function_res["errormsg"]["family"] = "Family is empty!!!"
    if not family.isalpha():
        function_res["errormsg"]["family"] = "Please enter only alphabetical characters for your family!!!"
        
    if not gender.strip():
        function_res["errormsg"]["gender"] = "Gender is empty!!!"
    elif gender not in ("male", "female", "other"):  
        function_res["errormsg"]["gender"] = "Gender not in male, female, other!!!"

    if not phone.strip():
        function_res["errormsg"]["phone"] = "Phone is empty!!!"
    else:
        result = load_data(file_path=file_data)

        if result["success"]:
            student_list = convert_strlist_to_dictlist(result["returndata"])

            for student in student_list:
                if student["phone"] == phone:
                    function_res["errormsg"]["phone"] = f"{phone} exists!!!"
                    break

        else:
            function_res["errormsg"]["DatasourceError"] = "File error!!!"
    if not phone.isdigit():
        function_res["errormsg"]["phone"] = "Invalid entry!!!"

    if not age.strip():
            function_res["errormsg"]["age"] = "age is empty!!!"
    if not age.isdigit():
        function_res["errormsg"]["age"] = "Invalid entry!!!"

    if not email.strip():
            function_res["errormsg"]["email"] = "email is empty!!!"

    if not ncode.strip():
        function_res["errormsg"]["ncode"] = "ncode is empty!!!"
    else:
        result = load_data(file_path=file_data)

        if result["success"]:
            student_list = convert_strlist_to_dictlist(result["returndata"])

            for student in student_list:
                if student["ncode"] == ncode:
                    function_res["errormsg"]["ncode"] = f"{ncode} exists!!!"
                    break

    # endregion

    if function_res["errormsg"]:
        function_res["success"] = False
        return function_res

    student = {
        "name": name,
        "family": family,
        "phone": phone,
        "gender": gender, 
        "age" : age,
        "ncode" : ncode,
        "email" : email
    }

    result = save_data(
        file_path=file_data,
        data=f"{student}\n",
        mode="a"
    )

    if result["success"]:
        function_res["success"] = True
        function_res["successmsg"]["success"] = "Success message!!!"
        return function_res

    else:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res


def get_student(*columns: str):
    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}

    result = load_data(file_path=file_data)

    if result["success"]:
        function_res["success"] = True

        student_list = convert_strlist_to_dictlist(result["returndata"])

        if columns:
            filter_data = []
            for student in student_list:
                item = {}
                for column in columns:
                    if column in student:
                        item[column] = student[column]
                filter_data.append(item)

            function_res["returndata"] = filter_data

        else:
            function_res["returndata"] = student_list

        return function_res

    else:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res


def remove_student(phone) -> dict:
    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}

    result = load_data(file_path=file_data)

    if not result["success"]:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res

    student_list = list(convert_strlist_to_dictlist(result["returndata"]))

    check_remove = False

    for student in student_list:
        if student["phone"] == phone:
            student_list.remove(student)
            check_remove = True
            break

    if not check_remove:
        function_res["success"] = False
        function_res["errormsg"]["phone"] = f"{phone} does not exist!!!"
        return function_res

    result = save_data(
        file_path=file_data,
        data=list(convert_dictlist_to_strlist(student_list)),
        mode="w",
        write_state="wl"
    )

    if result["success"]:
        function_res["success"] = True
        function_res["successmsg"]["success"] = "Success message!!!"
        return function_res

    else:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res


def edit_student(phone, name, family, gender , age , ncode , email) -> dict:
    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}
    # region validation
    if not name.strip():
        function_res["errormsg"]["name"] = "Name is empty!!!"

    if not family.strip():
        function_res["errormsg"]["family"] = "Family is empty!!!"

    if not gender.strip():
        function_res["errormsg"]["gender"] = "Gender is empty!!!"
    elif gender not in ("male", "female", "other"):
        function_res["errormsg"]["gender"] = "Gender not in male, female, other!!!"

    if not age.strip():
            function_res["errormsg"]["age"] = "age is empty!!!"
    if not age.isdigit():
        function_res["errormsg"]["age"] = "Invalid entry!!!"

    if not email.strip():
        function_res["errormsg"]["email"] = "Email is empty!!!"
    # endregion

    if function_res["errormsg"]:
        function_res["success"] = False
        return function_res

    result = load_data(file_path=file_data)

    if not result["success"]:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res

    student_list = list(convert_strlist_to_dictlist(result["returndata"]))

    check_edit = False

    for student in student_list:
        if student["phone"] == phone:
            student["name"] = name
            student["family"] = family
            student["gender"] = gender
            student["age"] = age
            student["ncode"] = ncode
            student["email"] = email
            check_edit = True
            break

    if not check_edit:
        function_res["success"] = False
        function_res["errormsg"]["phone"] = f"{phone} does not exist!!!"
        return function_res

    result = save_data(
        file_path=file_data,
        data=list(convert_dictlist_to_strlist(student_list)),
        mode="w",
        write_state="wl"
    )

    if result["success"]:
        function_res["success"] = True
        function_res["successmsg"]["success"] = "Success message!!!"
        return function_res

    else:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res


def login_btn_form(username , password):

    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}
        
    if not username.strip():
        function_res["errormsg"]["user_name"] = " Empty!"

    if not password.strip():
        function_res["errormsg"]["password"] = " Empty!"

    else:
        result = load_data(file_path=file_path)
        teacher_list = convert_strlist_to_dictlist(result["returndata"])

        for teacher in teacher_list:
                
            if teacher["user_name"] == username and teacher["password"] == password :
                    function_res["success"] = True
                    return function_res
            else :
                    function_res["success"] = False
                    function_res ["errormsg"] ["Bad User or Pass"] = "pls verify your username and password and try again!"              
                    
                      
    if function_res["success"]:
        function_res["success"] = True
        function_res["successmsg"]["success"] = "Success message!!!"
        return function_res

    else:
        function_res["success"] = False
        function_res["errormsg"]["DatasourceError"] = "File error!!!"
        return function_res   

           