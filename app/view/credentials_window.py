
# -*- coding: utf-8 -*-
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (QDialog, QWidget, QHBoxLayout, QVBoxLayout, QFormLayout, QLineEdit, QLabel, QPushButton, QCheckBox, QFrame, QMessageBox,)



class CredentialsWindow(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Acceso de credenciales")
        self.setFixedSize(450, 320)
        self.setWindowFlag(Qt.WindowType.WindowCloseButtonHint, True)
 
        self.domain_to_show = "@com.pe"
 
        self._build_ui()


    def _build_ui(self):
        # Top title / header
        title = QLabel("Registro")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setWeight(QFont.Weight.DemiBold)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        subtitle = QLabel("Si usted desea avanzar offline, puede graficar sin acceder credenciales (El archivo TR siempre es offline)")
        subtitle.setWordWrap(True)

        # Email row: local-part input + domain label
        self.email_local = QLineEdit()
        self.email_local.setPlaceholderText("Correo")  # transparent hint when empty
        self.email_local.setClearButtonEnabled(True)
        self.email_local.setMaxLength(64)  # typical local-part length
        self.email_local.setToolTip(f"Solo escribe la parte antes de '{self.domain_to_show}'")

        domain_label = QLabel(self.domain_to_show)
        domain_label.setObjectName("DomainLabel")

        email_row = QHBoxLayout()
        email_row.setSpacing(6)
        email_row.addWidget(self.email_local, stretch=2)
        email_row.addWidget(domain_label, stretch=0)

        # Password field
        self.password = QLineEdit()
        self.password.setPlaceholderText("Por ejemplo: Papitasfritas123")  # transparent hint when empty
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setClearButtonEnabled(True)
        self.password.setMaxLength(128)

        # Remember account
        self.remember_chk = QCheckBox("Recordar cuenta")

        # Buttons
        self.signin_btn = QPushButton("Aceptar")
        self.signin_btn.setDefault(True)
        self.cancel_btn = QPushButton("Cancelar")

        btn_row = QHBoxLayout()
        btn_row.addStretch(1)
        btn_row.addWidget(self.cancel_btn)
        btn_row.addWidget(self.signin_btn)

        # Form layout
        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)
        form.setFormAlignment(Qt.AlignmentFlag.AlignTop)
        form.setHorizontalSpacing(10)
        form.setVerticalSpacing(14)

        email_container = QWidget()
        email_container.setLayout(email_row)
        form.addRow("Correo:    ", email_container)
        form.addRow("Contraseña:", self.password)
        form.addRow("", self.remember_chk)

        # Divider line
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Sunken)

        # Root layout
        root = QVBoxLayout()
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(10)
        root.addWidget(title)
        root.addWidget(subtitle)
        root.addSpacing(4)
        root.addLayout(form)
        root.addWidget(divider)
        root.addLayout(btn_row)

        self.setLayout(root)

    def update_domain_to_show(self, new_domain):
        self.domain_to_show = new_domain   