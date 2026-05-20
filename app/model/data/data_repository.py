from PyQt6.QtCore import QObject, pyqtSignal

from pathlib import Path

import pandas as pd
import os

from selenium.webdriver.chrome.webdriver import WebDriver

from utils.ads_dialog import show_ads

from model.data.tr_data_model import TrDataModel
from model.data.pf_data_model import PfDataModel
from model.data.pit_data_model import PitDataModel

class DataRepository(QObject):
    one_line_data_loading_completed = pyqtSignal(dict)
    all_data_sent = pyqtSignal()

    def __init__(self, mail = '', password = ''):
        super().__init__()

        self.data_base_path = Path(r'app\resources')

        self.pf_parquet_path = self.data_base_path / r'data_parquet\pf_data'
        self.pf_excel_path = self.data_base_path / r'data_excel\pf_data'

        self.pit_parquet_path = self.data_base_path / r'data_parquet\pit_data'
        self.pit_excel_path = self.data_base_path / r'data_excel\pit_data'
        
        self.tr_parquet_path = self.data_base_path / r'data_parquet\tr_data'
        self.tr_excel_path = self.data_base_path / r'data_excel\tr_data'

        self.temporal_download_path = self.data_base_path / r'temporal_downloads'

        for path in [self.pf_parquet_path, self.pf_excel_path, self.pit_parquet_path, self.pit_excel_path, self.tr_excel_path, self.tr_parquet_path]:
            match path:
                case _ if 'pit' in str(path):
                    nom = 'PIT'
                case _ if 'tr' in str(path):
                    nom = 'TR'
                case _ if 'pf' in str(path):
                    nom = 'PF'    
                case _:
                    nom = ' <El programa no ubicó el tipo de archivo requerido aquí> '
                
            comments = f'Por favor, colocar los archivos Excel del {nom}\nen este folder que se acaba de abrir.\n{"Los archivos que falten, serán descargados del sharepoint automáticamente" if nom != 'tr' else ''}.\n\nPresionar Ok cuando desee continuar'
            
            manual_input_is_required = 'data_excel' in str(path) and not (mail and password)

            if not path.exists():
                path.mkdir(parents=True)
                if manual_input_is_required:
                    os.startfile(str(path))
                    show_ads(comments)
            elif not any(path.iterdir()) and manual_input_is_required:
                os.startfile(str(path))
                show_ads(comments)

        self.online_driver: WebDriver | None = None

        self.pf_data_model = PfDataModel(self.pf_parquet_path, self.pf_excel_path, self)
        self.pit_data_model = PitDataModel(self.pit_parquet_path, self.pit_excel_path, self)
        self.tr_data_model = TrDataModel(self.tr_parquet_path, self.tr_excel_path, self)

        self.tr_df: pd.DataFrame = self.tr_data_model.get_line_data()

        self.current_targets = set()

    def set_sp_credentials(self, mail, password):
        self.mail_credential = mail
        self.password_credential = password

    def load_data(self):
        # collected_data = {} # It's posisble to send more than one line, but it was commented due we want it to send data for each ready line data
        print(f'⚡  Thread started and self.current_targets are:\n{self.current_targets}\n')

        for current_target in self.current_targets:
            try:
                line_type_detected = self.check_type_by_name_(current_target)
                if line_type_detected=='pit':
                    # collected_data[current_target] = {'line_data': self.pit_data_model.get_line_data(current_target), 'line_type': 'pit', 'nominal': None}
                    line_data_ready = {current_target: {'line_data': self.pit_data_model.get_line_data(current_target), 'line_type': 'pit', 'nominal': None}}   ## Make it send a tuple(str, dict) and not a dict, so it has more sense
                    self.one_line_data_loading_completed.emit(line_data_ready)
                elif line_type_detected=='pf':
                    # collected_data[current_target] = {'line_data': self.pf_data_model.get_line_data(current_target), 'line_type': 'pf', 'nominal': self.tr_df.at[current_target, 'nom']}
                    line_data_ready = {current_target: {'line_data': self.pf_data_model.get_line_data(current_target), 'line_type': 'pf', 'nominal': self.tr_df.at[current_target, 'nom']}}
                    self.one_line_data_loading_completed.emit(line_data_ready)

                print(f' 📥   For the {'PIT' if self.check_type_by_name_(current_target)=='pit' else 'PF'} line {current_target}:\n')
            except Exception as e:
                print(f'‼️  There was an error in {current_target} extraction\n  -> {e}\n')
                #collected_data[current_target] = {'line_data': pd.DataFrame(columns=['Año', 'S HV [MVA]']), 'line_type': 'error', 'nominal': None}
                line_data_ready = {current_target: {'line_data': pd.DataFrame(columns=['Año', 'S HV [MVA]']), 'line_type': 'error', 'nominal': None}}
                self.one_line_data_loading_completed.emit(line_data_ready)

        if self.online_driver:
            self.finish_online_driver_()

        self.all_data_sent.emit()
        #self.one_line_data_loading_completed.emit(collected_data)
    
    def finish_online_driver_(self):
        self.online_driver.quit()
        self.online_driver = None

    def set_target(self, elements: set):
        self.current_targets = elements

    def remove_parquets(self, name_set_to_clean: set):
        for name_to_clean in name_set_to_clean:
            if self.check_type_by_name_(name_to_clean) == 'pit':
                self.delete_parquet_file(self.pit_parquet_path, name_to_clean)
            elif self.check_type_by_name_(name_to_clean)  == 'pf':
                self.delete_parquet_file(self.pf_parquet_path, name_to_clean)
            print(f"⛓️‍💥  {name_to_clean}'s cache deleted\n")

    def check_type_by_name_(self, name):
        if name[0:5] == '':
            return 'pit'
        else:
            return 'pf'
        
    def safe_tr_searching_(self, line_name_to_search):
        if line_name_to_search in self.tr_df.index:
            return self.tr_df.at[line_name_to_search, 'nom']
        else:
            print(f'⚠️  A nominal value for {line_name_to_search} could not be found.\n')
            return None

    def delete_parquet_file(self, directory_path: Path, file_name: str):

        # Construct the full path to the file
        file_to_delete = directory_path / file_name
        file_to_delete = file_to_delete.with_suffix('.parquet')

        try:
            # Check if the file exists before trying to delete it
            if file_to_delete.is_file():
                file_to_delete.unlink()
            else:
                print(f"‼⚠️  Warning: File {file_name} not found")
        except OSError as e:
            print(f"‼️  Error deleting file {file_name}: {e}")