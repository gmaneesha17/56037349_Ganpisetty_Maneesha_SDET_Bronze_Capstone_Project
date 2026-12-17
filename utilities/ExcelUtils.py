
# from openpyxl import load_workbook
# from pathlib import Path


# class ExcelUtils:

#     @staticmethod
#     def read_credentials():
#         project_root = Path(__file__).resolve().parent.parent
#         file_path = project_root / "testdata" / "TestData.xlsx"

#         workbook = load_workbook(file_path)
#         sheet = workbook.active

#         user_id = sheet["A2"].value
#         password = sheet["B2"].value

#         workbook.close()

#         return user_id, password


from openpyxl import Workbook, load_workbook
from pathlib import Path

class ExcelUtils:

    @staticmethod
    def create_excel():
        project_root = Path(__file__).resolve().parent.parent
        file_path = project_root / "testdata" / "TestData.xlsx"

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "LoginData"

        sheet["A1"] = "User ID"
        sheet["B1"] = "Password"

        # Enter your Guru99 demo credentials when prompted
        sheet["A2"] = input("Enter Guru99 User ID: ")
        sheet["B2"] = input("Enter Guru99 Password: ")

        workbook.save(file_path)
        workbook.close()

        print("Excel file created successfully:", file_path)

    @staticmethod
    def read_credentials():
        project_root = Path(__file__).resolve().parent.parent
        file_path = project_root / "testdata" / "TestData.xlsx"

        workbook = load_workbook(file_path)
        sheet = workbook.active

        user_id = sheet["A2"].value
        password = sheet["B2"].value

        workbook.close()

        return user_id, password