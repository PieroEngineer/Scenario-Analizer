from PyQt6.QtCore import Qt, QThread, QObject, pyqtSlot
from PyQt6.QtWidgets import QDialog, QMessageBox

from model.line_model import LineModel
from model.credential_model import CredentialModel

from model.data.data_repository import DataRepository

from view.data_selector_window import DataSelectorWindow
from view.ads.deteling_cache_ads_window import DeletingCacheAdsWindow
from view.credentials_window import CredentialsWindow

class DataSelectorController(QObject):
    def __init__(self, view: DataSelectorWindow, credential_view: CredentialsWindow, line_model: LineModel, credential_model: CredentialModel, app_controller):
        super().__init__()

        # Models
        self.line_model = line_model
        self.credential_model = credential_model

        # App controller
        self.app_controller = app_controller
        
        # Views
        self.view = view
        self.credential_view = credential_view

        # Initialization
        self.view.populate_tree(self.line_model.pf_name_map, 'pf')
        self.view.populate_tree(self.line_model.pit_name_map, 'pit')

        self.credential_view.update_domain_to_show(self.credential_model.get_online_domain())

        # Connections
        self.view.delete_cache_btn.clicked.connect(self.on_delete_cache_attempt_)
        self.view.accept_btn.clicked.connect(self.on_data_selected)
        self.view.accept_btn.clicked.connect(self.on_selection_finished)
        self.view.credential_btn.clicked.connect(self.on_openig_credential_modificator)

        self.credential_view.signin_btn.clicked.connect(self.on_sign_in)
        self.credential_view.cancel_btn.clicked.connect(self.credential_view.close)
    

    def on_openig_credential_modificator(self):
        print('🔐  Credentials window was oppened\n')
        
        credentials: dict[str, str] = self.credential_model.get_online_credentials()

        self.credential_view.email_local.setText(credentials['mail'].split('@')[0])
        self.credential_view.password.setText(credentials['password'])

        self.app_controller.open_credential_modificator()

    def on_sign_in(self):

        email = self.credential_view.email_local.text().strip() + self.credential_model.get_online_domain()
        pwd = self.credential_view.password.text()

        # Basic frontend validation feedback
        if not email or not pwd:    ## This part should be in the View, no in cotroller 
            QMessageBox.warning(
                self,
                "Hay elementos faltantes para aceptar",
                "Para aceptar debe ingresar ambas credenciales"
            )
        else:
            self.credential_view.close()

            self.credential_model.set_online_credentials(email, pwd)
            
            if self.credential_view.remember_chk.isChecked():
                self.credential_model.update_online_credentials(email, pwd)

    def on_data_selected(self): # Thread starter

        # Collect selected names
        selected_elements = self.collect_selected_names_()
        used_elements = set(self.line_model.get_current_lines().keys())

        print(f'✔️  selected_elements: {selected_elements}\n')
        print(f'🗳️  used_elements: {used_elements}\n')

        # If lines selected are different to the lines already used, skip this method
        if not selected_elements.issubset(used_elements):   ## Change here, make it consider only PIT and PF elements, maybe use a filter method in selected elements
            
            self.app_controller.on_data_loading() 

            # Repository is the worker
            current_credentials = self.credential_model.get_online_credentials()
            self.data_repository = DataRepository(current_credentials['mail'], current_credentials['password'])

            # Updating lines available
            new_lines = selected_elements - used_elements   ## It should be in a model (Maybe data_selector model) *
            print(f'🆕  new_lines: {new_lines}\n')

            self.data_repository.set_target(new_lines)

            credentials = self.credential_model.get_online_credentials()
            self.data_repository.set_sp_credentials(credentials['mail'], credentials['password'])

            # Configuring thread
            self.data_thread = QThread()
            self.data_repository.moveToThread(self.data_thread)

            self.data_thread.started.connect(self.data_repository.load_data)

            # Connections
            self.data_repository.one_line_data_loading_completed.connect(self.on_one_line_data_ready)
            self.data_repository.all_data_sent.connect(self.on_data_ready)

            # Clean up automatically after finish
            self.data_repository.all_data_sent.connect(self.data_thread.quit)
            self.data_repository.all_data_sent.connect(self.data_repository.deleteLater)
            self.data_thread.finished.connect(self.data_thread.deleteLater)

            self.data_thread.start()

    def on_delete_cache_attempt_(self):
        current_selected_names = self.collect_selected_names_()
        if current_selected_names:
            self.deleting_cache_add_window = DeletingCacheAdsWindow(current_selected_names)

            if self.deleting_cache_add_window.exec() == QDialog.DialogCode.Accepted:
                self.on_delete_cache_(current_selected_names)

        self.view.uncheck_all()
    def on_delete_cache_(self, current_selected_names):
        cache_removing_repository = DataRepository()
        
        cache_removing_repository.remove_parquets(current_selected_names)
        del cache_removing_repository
        self.view.show_temporal_message("Caché eliminado", 3000)
    
    def on_selection_finished(self):
        # Hide current window
        print('✍️  User clicked finished to select\n')
        self.view.hide()

        # Open main window, but with app controller
        self.app_controller.go_to_main_window()

    @pyqtSlot(dict)
    def on_one_line_data_ready(self, collected_data: dict):
        self.line_model.save_new_line_data(collected_data)
        self.app_controller.one_line_data_added()
    
    @pyqtSlot()
    def on_data_ready(self):
        self.app_controller.all_line_data_added()

    def collect_selected_names_(self):  ## It should be in a model (Maybe data_selector model) *
        checked_items = set()
        for tree in [self.view.pf_tree, self.view.pit_tree]:
            root = tree.invisibleRootItem()
            for i in range(root.childCount()):
                parent = root.child(i)
                for j in range(parent.childCount()):
                    child = parent.child(j)
                    if child.checkState(0) == Qt.CheckState.Checked:
                        checked_items.add(f'{parent.text(0)} {child.text(0)}')
        print(f'🗒️  Lines selected: {checked_items}\n')
        return checked_items