from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
)

class DeletingCacheAdsWindow(QDialog):
    def __init__(self, messages: list[str]):
        super().__init__()
        self.setWindowTitle("Borrando los datos")
        self.setModal(True)
        self.resize(250, 250)

        main_layout = QVBoxLayout(self)

        plural_consideration = 'Los datos a ser borrados serán los siguientes:\n' if len(messages)>1 else 'El dato a ser borrado será el siguiente:\n'
        title = QLabel(f"Los datos caché aceleran el proceso de carga, si los borra, se volverán a cargar\ndesde la fuente, ya sea desde un excel o desde la web.\n\n{plural_consideration}")
        title.setProperty("role", "title")
        main_layout.addWidget(title)

        for msg in messages:
            label = QLabel(f"• {msg}")
            label.setWordWrap(True)
            main_layout.addWidget(label)

        main_layout.addStretch()

        btn_layout = QHBoxLayout()

        cancel_btn = QPushButton("Cancelar")
        ok_btn = QPushButton("Continuar")

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(ok_btn)

        main_layout.addLayout(btn_layout)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.accept)
