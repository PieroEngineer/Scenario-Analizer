import time

from pathlib import Path

import pandas as pd

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

from PyQt6.QtWidgets import QErrorMessage

from utils.string_handle import sp_download_link_generator
from utils.file_control import delete_files_in_folder


class PitDataModel():    ## Once pf_data_model is finished, pass its similar logic here

    def __init__(self, parquet_folder_path, excel_folder_path, repository):
        super().__init__()
        self.parquet_folder_path: Path = parquet_folder_path
        self.excel_folder_path: Path = excel_folder_path
        self.repository = repository

        self.possible_errors_window = QErrorMessage()

    def get_line_data(self, data_name) -> pd.DataFrame:
        
        filename = data_name[:19]
        area = data_name[20:]

        df = self.load_data_from_local_(filename, area)   # Here data is load and not process like pf because the name is needed for the process

        if df.empty:
            self.download_data_online(sp_download_link_generator('pit', filename), filename)
            df = self.load_data_from_local_(filename, area)

            if df.empty:
                print(f'⚠️  Data for {filename} is still empty even though is called from online\n')
        return df


    def process_data_(self, df: pd.DataFrame, area):
        try:
            df = df.groupby('SSEE').sum()
            df: pd.DataFrame = df.loc[area].reset_index()

            df.columns = ['Año', 'S HV [MVA]']
            df['Año'] = df['Año'].astype(int)
        except Exception as e:
            print(f'‼️ There was an error processing the PIT data\nError:\n{e}')
            return pd.DataFrame()
        
        return df

    def load_data_from_local_(self, filename, area):
        try:
            parquet_path = self.parquet_folder_path / f'{filename}.parquet'

            if filename in self.parquet_folder_path.iterdir():

                df = pd.read_parquet(parquet_path)     #TODO: Verify if extension is needed

            else:
                excel_path = self.excel_folder_path / f'{filename}.xlsx'
                
                df = pd.read_excel(excel_path, sheet_name=-1, header=6)
                used_columns = [year for year in list(df.columns) if isinstance(year, int)] + ['SSEE']
                df = df[used_columns]
                df = df.dropna(subset='SSEE')

                df.to_parquet(parquet_path, index=False)

            return self.process_data_(df, area)
        except Exception as e:
            print(f'⚠️  PIT file "{filename}" not found in local\nError:\n{e}')
            return pd.DataFrame()

    def download_data_online(   ## r'https://your-company.sharepoint.com'
        self, 
        download_url: str,
        filename: str,
        headless: bool = False
    ):

        if not self.repository.online_driver:

            chrome_options = Options()
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--no-sandbox")

            if headless:
                chrome_options.add_argument("--headless=new")

            # Configure auto-download (no popup)
            prefs = {
                "download.default_directory": str(self.repository.temporal_download_path.resolve()),
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True,
            }
            chrome_options.add_experimental_option("prefs", prefs)

            chromedriver_path = r"app\resources\google_driver\chromedriver-win64\chromedriver.exe"

            self.repository.online_driver = webdriver.Chrome(
                service=Service(chromedriver_path),
                options=chrome_options
            )

            timeout_per_file = 60

            try:
                # Navigate to download
                print("🔐  Please log in using the opened browser...\n")
                self.repository.online_driver.get(download_url)

                # Waiting for items availability
                wait = WebDriverWait(self.repository.online_driver, 10)

                # Automating email accessing
                email = wait.until(
                    EC.element_to_be_clickable((By.ID, "i0116"))
                )
                email.clear()
                email.send_keys(self.repository.mail_credential) 
                print(f'#️⃣  E-mail written\n')    

                email_done_btn = wait.until(
                    EC.element_to_be_clickable((By.ID, "idSIButton9"))
                )
                email_done_btn.click()
                print(f'🖱️  Continue button clicked\n')

                time.sleep(2)

                # Automating email accessing
                password = wait.until(
                    EC.element_to_be_clickable((By.ID, "i0118"))
                )
                password.clear()
                password.send_keys(self.repository.password_credential) 
                print(f'#️⃣  Password written\n')    

                password_done_btn = wait.until(
                    EC.element_to_be_clickable((By.ID, "idSIButton9"))
                )
                password_done_btn.click()
                print(f'🖱️  Continue button clicked\n') 

                time.sleep(2)

                password_done_btn = wait.until(
                    EC.element_to_be_clickable((By.ID, "idSIButton9"))
                )
                password_done_btn.click()
                print(f'🖱️  Continue button clicked\n')
            
            except Exception as e:
                print(f'‼️  There was an error with the credentials, please continue Manually')

        else:
            timeout_per_file = 30

            # Navigate to download
            print("🔐  Please log in using the opened browser...\n")
            self.repository.online_driver.get(download_url)

        try:
            source: Path = self.repository.temporal_download_path / f'{filename}.xlsx'

            # Wait for current downloading
            start_time = time.time()

            while (not source.exists()) and (time.time() - start_time < timeout_per_file):
                time.sleep(1)

            if time.time()-start_time < timeout_per_file:
                print(f"⬇️  {filename} Download completed\n")
            else:
                print(f"‼️  It seems there was a problem downloading {filename}\n")

            time.sleep(5)

            # Move the file
            try:
                destination: Path = self.excel_folder_path / f'{filename}.xlsx'
                source.rename(destination)
                print("🔁  File correctly moved\n")
            except Exception as e:
                print(f"‼️  Error when file was being moving | {e}\n")
            
            delete_files_in_folder(self.repository.temporal_download_path)

        except Exception as e:
            print(f"‼️  Data couldn't be downloaded | {e}\n")