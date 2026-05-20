QSS = """
/* =========================
   GLOBAL
========================= */
* {
    font-family: "Segoe UI", "Inter", "Arial";
    font-size: 13px;
    color: #003087;
}

QMainWindow, QWidget {
    background-color: white;
}

/* =========================
   LABELS
========================= */
QLabel {
    color: #003087;
}

QLabel[role="title"] {
    font-size: 18px;
    font-weight: bold;
}

QLabel[role="subtitle"] {
    font-size: 14px;
    color: #0099FF;
}

/* =========================
   BUTTONS
========================= */
QPushButton {
    background-color: #0099FF;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 6px 0px;
}

QPushButton:hover {
    background-color: #007ACC;
}

QPushButton:pressed {
    background-color: #003087;
}

QPushButton:disabled {
    background-color: #BFDFFF;
    color: white;
}

/* Accent / destructive button */
QPushButton[variant="danger"] {
    background-color: #FE5000;
}

QPushButton[variant="danger"]:hover {
    background-color: #E04500;
}


/* =========================
   INPUTS
========================= */
QLineEdit, QComboBox {
    background-color: white;
    border: 1px solid #0099FF;
    border-radius: 6px;
    padding: 5px 8px;
    color: #003087;
}

QLineEdit:focus, QComboBox:focus {
    border: 2px solid #003087;
}

QComboBox::drop-down {
    border: none;
}

QComboBox QAbstractItemView {
    background-color: white;
    selection-background-color: #0099FF;
    selection-color: white;
}

/* =========================
   CHECKBOX
========================= */
QCheckBox {
    spacing: 6px;
}

QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 1px solid #0099FF;
}

QCheckBox::indicator:checked {
    background-color: #0099FF;
    border: 1px solid #003087;
}

/* =========================
   TREE WIDGET CHECKBOX FIX
========================= */
QTreeWidget::indicator {
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 1px solid #0099FF;
    background-color: white;
}

QTreeWidget::indicator:checked {
    background-color: #0099FF;
    border: 1px solid #003087;
}


/* =========================
   GROUP BOX
========================= */
QGroupBox {
    border: 1px solid #0099FF;
    border-radius: 8px;
    margin-top: 12px;
    padding: 10px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 6px;
    font-weight: bold;
    color: #003087;
}

/* =========================
   FRAMES / SEPARATORS
========================= */
QFrame {
    border: none;
}

QFrame[frameShape="4"] { /* HLine */
    background-color: #0099FF;
    height: 1px;
}

/* =========================
   SCROLL AREA
========================= */
QScrollArea {
    border: none;
}

QScrollBar:vertical {
    background: #E6F2FF;
    width: 10px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background: #0099FF;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #003087;
}

QScrollBar::add-line,
QScrollBar::sub-line {
    height: 0;
}

QScrollArea#mainScroll QWidget {
    background-color: #E6F2FF;
}

QScrollArea#mainScroll QPushButton {
    background-color: #FE5000;
    color: white;
}

QScrollArea#mainScroll QPushButton:hover {
    background-color: #DD4400;
}

QScrollArea#mainScroll QPushButton:pressed {
    background-color: #BD3900;
}

/* =========================
   TREE WIDGET
========================= */
QTreeWidget {
    border: 1px solid #0099FF;
    border-radius: 6px;
    background-color: white;
    alternate-background-color: #F5FAFF;
}

QTreeWidget::item {
    padding: 6px;
}

QTreeWidget::item:selected {
    background-color: #0099FF;
    color: black;
}

QTreeWidget::item:hover {
    background-color: #E6F2FF;
}

/* =========================
   DIALOGS
========================= */
QDialog {
    background-color: white;
}

QDialog QLabel {
    font-size: 13px;
}

/* =========================
   TOOLTIP
========================= */
QToolTip {
    background-color: #003087;
    color: white;
    border-radius: 4px;
}

"""