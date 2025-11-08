from genericpath import isfile
from typing import Iterable, Literal


def save_data(file_path: str, data: str | Iterable[str], mode: Literal["a", "w"] = "w", write_state: Literal["wr", "wl"] = "wr") -> dict:

    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}
    
    file_object = open(file=file_path, mode=mode)
    
    if write_state == "wr":
        file_object.write(data)
    elif write_state == "wl":
        file_object.writelines(data)
    

    file_object.close()

    function_res["success"] = True
    return function_res


def load_data(file_path: str) -> dict:

    function_res = {"success": None, "errormsg": {},
                    "successmsg": {}, "returndata": None}

    if not isfile(file_path):
        file_object = open(file=file_path, mode="x")
        file_object.close()

        function_res["success"] = True
        function_res["returndata"] = []
        return function_res

        # function_res["success"] = False

    file_object = open(file=file_path)
    res = file_object.readlines()
    file_object.close()

    function_res["success"] = True
    function_res["returndata"] = res
    return function_res

    # function_res["success"] = False



