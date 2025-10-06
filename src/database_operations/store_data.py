import json
database_path = r'D:\modustack\src\database_operations\database\database.json'

class StoreDB:
    def __init__(self):
        pass

    def store_application(self, app_data):
        with open(database_path, 'r+') as file:
            data = json.load(file)
            data['applications'].append(app_data)
            file.seek(0)
            json.dump(data, file, indent=4)