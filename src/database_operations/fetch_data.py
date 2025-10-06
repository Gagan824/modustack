import json

database_path = r'D:\modustack\src\database_operations\database\database.json'
class FetchDB:
    def __init__(self):
        pass

    def get_application_names(self):
        with open(database_path, 'r') as file:
            data = json.load(file)
        return [list(app.keys())[0] for app in data['applications']]
    
    def get_max_layers(self):
        with open(database_path, 'r') as file:
            data = json.load(file)
        return data['max_layers']
    
    def get_max_applications(self):
        with open(database_path, 'r') as file:
            data = json.load(file)
        return data['max_applications']
    
    def get_application_types(self):
        with open(database_path, 'r') as file:
            data = json.load(file)
        return data['application_types']
    
    def get_credentials(self):
        with open(database_path, 'r') as file:
            data = json.load(file)
        return data['username'], data['password']