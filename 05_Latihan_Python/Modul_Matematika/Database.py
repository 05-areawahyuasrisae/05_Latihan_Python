import gspread

gc = gspread.service_account(
    filename="Modul_Matematika/credentials.json"
)

sheet = gc.open("Untitled spreadsheet").sheet1


def login(username, password):
    data = sheet.get_all_records()

    for user in data:
        if user["Username"] == username and str(user["Password"]) == password:
            return True

    return False


def register(username, password):
    data = sheet.get_all_records()

    for user in data:
        if user["Username"] == username:
            return False

    sheet.append_row([username, password])
    return True