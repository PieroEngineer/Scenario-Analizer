import json

from pathlib import Path

class CredentialModel:
    def __init__(self):
        self.domain = "@com.pe"

        self.data_base_path = Path(r'app\resources')
        self.credential_folder_path = self.data_base_path / 'user_credentials'
        self.credential_path = self.credential_folder_path / 'credentials.json'

        if not self.credential_folder_path.exists():
            self.credential_folder_path.mkdir(parents=True)
            self.update_online_credentials('', '')

        self.set_online_credentials(**self.load_online_credentials())

    def get_online_domain(self):
        return self.domain

    def get_online_credentials(self):
        return {
            "mail": self.online_mail,
            "password": self.online_password 
        }

    def set_online_credentials(self, mail: str, password: str):
        self.online_mail = mail
        self.online_password = password

    def load_online_credentials(self):

        try:
            with open(self.credential_path, 'r') as file:
                data = json.load(file)
                
                return {
                    "mail": data['mail'],
                    "password": data['password'] 
                }
            
        except FileNotFoundError:
            print(f"‼️  Error: The file {self.credential_path} was not found.")
        except json.JSONDecodeError:
            print(f"‼️  Error: Could not decode JSON from the file {self.credential_path}.")

    def update_online_credentials(self, mail: str, password: str):
        try:
            with open(self.credential_path, 'w') as file:

                data = {
                    "mail": mail,
                    "password": password 
                }

                # use 'indent=4' for pretty-printing the JSON file
                json.dump(data, file, indent=4)
            print("File successfully updated.")
        except IOError as e:
            print(f"Error writing to file: {e}")

if __name__ == '__main__':
    a = CredentialModel()