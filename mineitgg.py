import os
import sys
import shutil
import json
import subprocess
import threading
import urllib.request
import ssl
import webbrowser
from PySide6 import QtCore, QtGui, QtWidgets

# Set path constants
if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
    BUNDLE_DIR = sys._MEIPASS
else:
    BUNDLE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_DIR = os.path.join(os.environ.get('LOCALAPPDATA', os.path.expanduser('~')), 'mineitgg')
BIN_DIR = os.path.join(APP_DIR, 'bin')
SAVES_DIR = os.path.join(APP_DIR, 'saves')
PROFILES_DIR = os.path.join(APP_DIR, 'profiles')
ACTIVE_SERVER_DIR = os.path.join(APP_DIR, 'active_server')
GLOBAL_CONFIG_FILE = os.path.join(APP_DIR, 'global_config.json')

# Bypass SSL verification
SSL_CONTEXT = ssl._create_unverified_context()

DRIVE_JSON_URL = "https://drive.google.com/uc?export=download&id=1NkPx8pmFAanzdURhtC-ZXxAdk0VmYsr8"

# Tokyo Night Vibrant Dark QSS
VIBRANT_DARK_STYLE = """
QMainWindow {
    background-color: #1a1b26;
}

QWidget {
    color: #c0caf5;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 14px;
}

QLabel {
    color: #c0caf5;
}

QLabel#titleLabel {
    font-size: 38px;
    font-weight: bold;
    color: #7dcfff;
    qproperty-alignment: AlignCenter;
}

/* Vibrant modern buttons */
QPushButton {
    background-color: #24283b;
    border: 2px solid #bb9af3;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: bold;
    color: #bb9af3;
}

QPushButton:hover {
    background-color: #bb9af3;
    color: #1a1b26;
}

QPushButton:pressed {
    background-color: #9d7cd8;
    border-color: #9d7cd8;
}

QPushButton#cyanBtn {
    border-color: #7dcfff;
    color: #7dcfff;
}

QPushButton#cyanBtn:hover {
    background-color: #7dcfff;
    color: #1a1b26;
}

QPushButton#pinkBtn {
    border-color: #f7768e;
    color: #f7768e;
}

QPushButton#pinkBtn:hover {
    background-color: #f7768e;
    color: #1a1b26;
}

QDialog {
    background-color: #1f2335;
    border: 2px solid #7dcfff;
    border-radius: 12px;
}

QLineEdit, QComboBox, QPlainTextEdit {
    background-color: #24283b;
    border: 1px solid #414868;
    border-radius: 6px;
    padding: 6px;
    color: #c0caf5;
}

QLineEdit:focus, QComboBox:focus, QPlainTextEdit:focus {
    border: 1px solid #7dcfff;
}

QSpinBox {
    background-color: #24283b;
    border: 1px solid #414868;
    border-radius: 6px;
    color: #c0caf5;
    min-height: 32px;
}

QSpinBox::up-button, QSpinBox::down-button {
    width: 20px;
    background-color: #1f2335;
    border-left: 1px solid #414868;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #bb9af3;
}

QSpinBox::up-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-bottom: 5px solid #c0caf5;
    width: 0;
    height: 0;
}

QSpinBox::down-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #c0caf5;
    width: 0;
    height: 0;
}

QCheckBox {
    spacing: 8px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    background-color: #24283b;
    border: 1px solid #414868;
    border-radius: 4px;
}

QCheckBox::indicator:checked {
    background-color: #7dcfff;
    border: 1px solid #7dcfff;
}

QListWidget {
    background-color: #1f2335;
    border: 1px solid #414868;
    border-radius: 8px;
    padding: 5px;
    color: #c0caf5;
}

QListWidget::item {
    padding: 8px;
    border-bottom: 1px solid #24283b;
}

QListWidget::item:selected {
    background-color: #2e3440;
    color: #7dcfff;
    border-radius: 4px;
}

QGroupBox {
    border: 1px solid #414868;
    border-radius: 8px;
    margin-top: 15px;
    padding-top: 15px;
    font-weight: bold;
    color: #7dcfff;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
}

QScrollBar:vertical {
    border: none;
    background: #16161e;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background: #414868;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #7dcfff;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

QTabWidget::pane {
    border: 1px solid #414868;
    background: #1f2335;
    border-radius: 8px;
    padding: 10px;
}

QTabBar::tab {
    background: #16161e;
    border: 1px solid #414868;
    padding: 8px 16px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    color: #a9b1d6;
    margin-right: 4px;
}

QTabBar::tab:selected {
    background: #1f2335;
    border-bottom-color: #1f2335;
    color: #7dcfff;
    font-weight: bold;
}

QProgressBar {
    background-color: #24283b;
    border: 1px solid #414868;
    border-radius: 6px;
    text-align: center;
    color: #ffffff;
    font-weight: bold;
}

QProgressBar::chunk {
    background-color: #7dcfff;
    border-radius: 5px;
}
"""

# Premium Soft Gray Light QSS (Cozy Dimmed Vibe)
VIBRANT_LIGHT_STYLE = """
QMainWindow {
    background-color: #e3e5e8;
}

QWidget {
    color: #2e3338;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 14px;
}

QLabel {
    color: #2e3338;
}

QLabel#titleLabel {
    font-size: 38px;
    font-weight: bold;
    color: #4f545c;
    qproperty-alignment: AlignCenter;
}

/* Cozy elegant buttons with soft slate accent */
QPushButton {
    background-color: #ffffff;
    border: 2px solid #72767d;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: bold;
    color: #4f545c;
}

QPushButton:hover {
    background-color: #72767d;
    color: #ffffff;
}

QPushButton:pressed {
    background-color: #4f545c;
    border-color: #4f545c;
    color: #ffffff;
}

QPushButton#cyanBtn {
    border-color: #23a55a;
    color: #23a55a;
}

QPushButton#cyanBtn:hover {
    background-color: #23a55a;
    color: #ffffff;
}

QPushButton#pinkBtn {
    border-color: #da373c;
    color: #da373c;
}

QPushButton#pinkBtn:hover {
    background-color: #da373c;
    color: #ffffff;
}

QDialog {
    background-color: #f2f3f5;
    border: 2px solid #72767d;
    border-radius: 12px;
}

QLineEdit, QComboBox, QPlainTextEdit {
    background-color: #ffffff;
    border: 1px solid #cccdd0;
    border-radius: 6px;
    padding: 6px;
    color: #2e3338;
}

QLineEdit:focus, QComboBox:focus, QPlainTextEdit:focus {
    border: 1px solid #72767d;
}

QSpinBox {
    background-color: #ffffff;
    border: 1px solid #cccdd0;
    border-radius: 6px;
    color: #2e3338;
    min-height: 32px;
}

QSpinBox::up-button, QSpinBox::down-button {
    width: 20px;
    background-color: #e3e5e8;
    border-left: 1px solid #cccdd0;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #72767d;
}

QSpinBox::up-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-bottom: 5px solid #2e3338;
    width: 0;
    height: 0;
}

QSpinBox::down-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #2e3338;
    width: 0;
    height: 0;
}

QCheckBox {
    spacing: 8px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    background-color: #ffffff;
    border: 1px solid #cccdd0;
    border-radius: 4px;
}

QCheckBox::indicator:checked {
    background-color: #72767d;
    border: 1px solid #72767d;
}

QListWidget {
    background-color: #ffffff;
    border: 1px solid #cccdd0;
    border-radius: 8px;
    padding: 5px;
    color: #2e3338;
}

QListWidget::item {
    padding: 8px;
    border-bottom: 1px solid #f2f3f5;
}

QListWidget::item:selected {
    background-color: #e3e5e8;
    color: #2e3338;
    border-radius: 4px;
}

QGroupBox {
    border: 1px solid #cccdd0;
    border-radius: 8px;
    margin-top: 15px;
    padding-top: 15px;
    font-weight: bold;
    color: #4f545c;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
}

QScrollBar:vertical {
    border: none;
    background: #f2f3f5;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background: #cccdd0;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #72767d;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

QTabWidget::pane {
    border: 1px solid #cccdd0;
    background: #f2f3f5;
    border-radius: 8px;
    padding: 10px;
}

QTabBar::tab {
    background: #e3e5e8;
    border: 1px solid #cccdd0;
    padding: 8px 16px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    color: #4f545c;
    margin-right: 4px;
}

QTabBar::tab:selected {
    background: #f2f3f5;
    border-bottom-color: #f2f3f5;
    color: #2e3338;
    font-weight: bold;
}

QProgressBar {
    background-color: #ffffff;
    border: 1px solid #cccdd0;
    border-radius: 6px;
    text-align: center;
    color: #2e3338;
    font-weight: bold;
}

QProgressBar::chunk {
    background-color: #72767d;
    border-radius: 5px;
}
"""


class LogReaderThread(QtCore.QThread):
    log_signal = QtCore.Signal(str)

    def __init__(self, process, prefix=""):
        super().__init__()
        self.process = process
        self.prefix = prefix

    def run(self):
        while True:
            line = self.process.stdout.readline()
            if not line:
                break
            try:
                decoded = line.decode('utf-8', errors='replace').strip()
            except Exception:
                decoded = line.decode('cp866', errors='replace').strip()
            self.log_signal.emit(f"[{self.prefix}] {decoded}")


class DownloadVersionThread(QtCore.QThread):
    progress_signal = QtCore.Signal(int)
    status_signal = QtCore.Signal(str)
    finished_signal = QtCore.Signal(bool, str)

    def __init__(self, filename, download_url):
        super().__init__()
        self.filename = filename
        self.download_url = download_url

    def run(self):
        try:
            self.status_signal.emit("Connecting...")
            dest_dir = os.path.join(BIN_DIR, 'templates')
            os.makedirs(dest_dir, exist_ok=True)
            
            out_filename = self.filename
            if not out_filename.endswith('.jar'):
                out_filename += ".jar"
            dest_path = os.path.join(dest_dir, out_filename)

            self.status_signal.emit(f"Downloading {out_filename}...")
            req = urllib.request.Request(self.download_url, headers={'User-Agent': 'Mozilla/5.0'})
            
            with urllib.request.urlopen(req, context=SSL_CONTEXT) as response:
                total_size = int(response.info().get('Content-Length', 0))
                downloaded = 0
                block_size = 8192
                with open(dest_path, 'wb') as f:
                    while True:
                        buffer = response.read(block_size)
                        if not buffer:
                            break
                        downloaded += len(buffer)
                        f.write(buffer)
                        if total_size > 0:
                            percent = int(downloaded * 100 / total_size)
                            self.progress_signal.emit(percent)
            
            self.finished_signal.emit(True, out_filename)
        except Exception as e:
            self.finished_signal.emit(False, str(e))


class PaperVersionsThread(QtCore.QThread):
    versions_signal = QtCore.Signal(list)

    def run(self):
        try:
            req = urllib.request.Request(DRIVE_JSON_URL, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, context=SSL_CONTEXT) as response:
                data = json.loads(response.read().decode('utf-8'))
                parsed_list = []
                for item in data:
                    name = item.get("имя") or item.get("name")
                    url = item.get("ссылка") or item.get("link") or item.get("url")
                    if name and url:
                        parsed_list.append({"name": name, "url": url})
                self.versions_signal.emit(parsed_list)
        except Exception as e:
            print(f"Error fetching: {e}")
            self.versions_signal.emit([])


class DownloadVersionDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Download Core")
        self.resize(420, 380)
        self.downloaded_jar = None
        self.versions_data = []
        self.init_ui()

    def init_ui(self):
        layout = QtWidgets.QVBoxLayout(self)

        title = QtWidgets.QLabel("DOWNLOAD MINECRAFT CORE")
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: #bb9af3;")
        layout.addWidget(title)

        layout.addWidget(QtWidgets.QLabel("Select Version (Google Drive):"))
        self.version_combo = QtWidgets.QComboBox()
        self.version_combo.addItem("Loading...")
        layout.addWidget(self.version_combo)

        self.status_label = QtWidgets.QLabel("Status: Connecting...")
        layout.addWidget(self.status_label)

        self.progress_bar = QtWidgets.QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        layout.addWidget(self.progress_bar)

        manual_group = QtWidgets.QGroupBox("Manual Fallback")
        manual_layout = QtWidgets.QVBoxLayout(manual_group)
        
        info_lbl = QtWidgets.QLabel("Open Google Drive directly if needed:")
        info_lbl.setStyleSheet("font-size: 11px;")
        manual_layout.addWidget(info_lbl)

        web_btn = QtWidgets.QPushButton("🌐 Open Google Drive Folder")
        web_btn.setObjectName("cyanBtn")
        web_btn.clicked.connect(self.open_drive_folder)
        manual_layout.addWidget(web_btn)

        folder_btn = QtWidgets.QPushButton("📁 Open Templates Folder")
        folder_btn.clicked.connect(self.open_templates_dir)
        manual_layout.addWidget(folder_btn)

        layout.addWidget(manual_group)

        btn_layout = QtWidgets.QHBoxLayout()
        self.cancel_btn = QtWidgets.QPushButton("Cancel / Done")
        self.cancel_btn.clicked.connect(self.reject)
        
        self.dl_btn = QtWidgets.QPushButton("Download")
        self.dl_btn.setObjectName("cyanBtn")
        self.dl_btn.setEnabled(False)
        self.dl_btn.clicked.connect(self.start_download)

        btn_layout.addWidget(self.cancel_btn)
        btn_layout.addWidget(self.dl_btn)
        layout.addLayout(btn_layout)

        self.load_versions_thread = PaperVersionsThread()
        self.load_versions_thread.versions_signal.connect(self.versions_loaded)
        self.load_versions_thread.start()

    def versions_loaded(self, versions):
        self.version_combo.clear()
        if versions:
            self.versions_data = versions
            for v in versions:
                self.version_combo.addItem(v["name"])
            self.dl_btn.setEnabled(True)
            self.status_label.setText("Status: Ready to download.")
        else:
            self.version_combo.addItem("Error.")
            self.status_label.setText("Status: Connection failed.")

    def open_drive_folder(self):
        webbrowser.open("https://drive.google.com/drive/folders/1_SdTXKMBaaaOjjvGwx6e5QEQ0oM70b6S?usp=sharing")

    def open_templates_dir(self):
        templates_path = os.path.join(BIN_DIR, 'templates')
        os.makedirs(templates_path, exist_ok=True)
        os.startfile(templates_path)

    def start_download(self):
        index = self.version_combo.currentIndex()
        if index < 0 or index >= len(self.versions_data):
            return
        
        selected_version = self.versions_data[index]
        filename = selected_version["name"]
        download_url = selected_version["url"]
        
        self.dl_btn.setEnabled(False)
        self.version_combo.setEnabled(False)
        self.cancel_btn.setEnabled(False)

        self.dl_thread = DownloadVersionThread(filename, download_url)
        self.dl_thread.progress_signal.connect(self.progress_bar.setValue)
        self.dl_thread.status_signal.connect(self.status_label.setText)
        self.dl_thread.finished_signal.connect(self.download_finished)
        self.dl_thread.start()

    def download_finished(self, success, result):
        self.cancel_btn.setEnabled(True)
        if success:
            self.downloaded_jar = result
            QtWidgets.QMessageBox.information(self, "Success", f"Downloaded {result} successfully!")
            self.accept()
        else:
            self.dl_btn.setEnabled(True)
            self.version_combo.setEnabled(True)
            self.status_label.setText("Status: failed")
            QtWidgets.QMessageBox.critical(self, "Error", f"Download failed: {result}")


class SettingsDialog(QtWidgets.QDialog):
    def __init__(self, parent=None, profile_name="default", settings_data=None):
        super().__init__(parent)
        self.parent_window = parent
        self.profile_name = profile_name
        self.profile_dir = os.path.join(PROFILES_DIR, profile_name)
        self.profile_mods_dir = os.path.join(self.profile_dir, 'mods')
        os.makedirs(self.profile_mods_dir, exist_ok=True)
        self.profile_plugins_dir = os.path.join(self.profile_dir, 'plugins')
        os.makedirs(self.profile_plugins_dir, exist_ok=True)

        self.setWindowTitle(f"Settings - {profile_name}")
        self.resize(620, 720)
        self.settings_data = settings_data or {}
        
        # Add fade in animation for dialog window loading
        self.setWindowOpacity(0.0)
        self.win_anim = QtCore.QPropertyAnimation(self, b"windowOpacity")
        self.win_anim.setDuration(250)
        self.win_anim.setStartValue(0.0)
        self.win_anim.setEndValue(1.0)
        self.win_anim.start()

        self.init_ui()

    def animate_tab_change(self, index):
        widget = self.tabs.widget(index)
        if widget:
            effect = QtWidgets.QGraphicsOpacityEffect(widget)
            widget.setGraphicsEffect(effect)
            self.tab_anim = QtCore.QPropertyAnimation(effect, b"opacity")
            self.tab_anim.setDuration(180)
            self.tab_anim.setStartValue(0.0)
            self.tab_anim.setEndValue(1.0)
            def clear_effect():
                widget.setGraphicsEffect(None)
            self.tab_anim.finished.connect(clear_effect)
            self.tab_anim.start()

    def init_ui(self):
        layout = QtWidgets.QVBoxLayout(self)

        title = QtWidgets.QLabel(f"SERVER CONFIGURATION - {self.profile_name.upper()}")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #bb9af3; margin-bottom: 5px;")
        layout.addWidget(title)

        self.tabs = QtWidgets.QTabWidget()
        self.tabs.currentChanged.connect(self.animate_tab_change)
        layout.addWidget(self.tabs)

        # Tab 1: General Settings
        tab_general = QtWidgets.QWidget()
        self.tabs.addTab(tab_general, "General")
        gen_scroll = QtWidgets.QScrollArea()
        gen_scroll.setWidgetResizable(True)
        gen_content = QtWidgets.QWidget()
        gen_layout = QtWidgets.QFormLayout(gen_content)

        ver_selection_layout = QtWidgets.QVBoxLayout()
        self.version_input = QtWidgets.QComboBox()
        self.populate_versions()
        self.version_input.setCurrentText(self.settings_data.get("server-jar", "server.jar"))
        ver_selection_layout.addWidget(self.version_input)

        buttons_layout = QtWidgets.QHBoxLayout()
        dl_ver_btn = QtWidgets.QPushButton("Download Core")
        dl_ver_btn.setObjectName("cyanBtn")
        dl_ver_btn.clicked.connect(self.open_paper_downloader)
        
        del_ver_btn = QtWidgets.QPushButton("Delete Selected Core")
        del_ver_btn.setObjectName("pinkBtn")
        del_ver_btn.clicked.connect(self.delete_current_core)
        
        buttons_layout.addWidget(dl_ver_btn)
        buttons_layout.addWidget(del_ver_btn)
        ver_selection_layout.addLayout(buttons_layout)

        gen_layout.addRow("Minecraft Core (Jar):", ver_selection_layout)

        self.motd_input = QtWidgets.QLineEdit(self.settings_data.get("motd", "A Minecraft Server powered by MineItGG"))
        gen_layout.addRow("MOTD:", self.motd_input)

        self.max_players_input = QtWidgets.QSpinBox()
        self.max_players_input.setRange(1, 1000)
        self.max_players_input.setValue(self.settings_data.get("max-players", 20))
        gen_layout.addRow("Max Players:", self.max_players_input)

        self.spawn_protection_input = QtWidgets.QSpinBox()
        self.spawn_protection_input.setRange(0, 1000)
        self.spawn_protection_input.setValue(self.settings_data.get("spawn-protection", 16))
        gen_layout.addRow("Spawn Protection:", self.spawn_protection_input)

        self.difficulty_input = QtWidgets.QComboBox()
        self.difficulty_input.addItems(["peaceful", "easy", "normal", "hard"])
        self.difficulty_input.setCurrentText(self.settings_data.get("difficulty", "easy"))
        gen_layout.addRow("Difficulty:", self.difficulty_input)

        self.gamemode_input = QtWidgets.QComboBox()
        self.gamemode_input.addItems(["survival", "creative", "adventure", "spectator"])
        self.gamemode_input.setCurrentText(self.settings_data.get("gamemode", "survival"))
        gen_layout.addRow("Gamemode:", self.gamemode_input)

        # Server Icon Row
        icon_layout = QtWidgets.QHBoxLayout()
        self.icon_preview = QtWidgets.QLabel()
        self.icon_preview.setFixedSize(64, 64)
        self.icon_preview.setStyleSheet("border: 1px dashed #414868; background-color: #24283b;")
        self.icon_preview.setScaledContents(True)
        self.load_icon_preview()
        
        icon_btns = QtWidgets.QVBoxLayout()
        upload_icon_btn = QtWidgets.QPushButton("Upload Icon")
        upload_icon_btn.setObjectName("cyanBtn")
        upload_icon_btn.clicked.connect(self.upload_server_icon)
        
        remove_icon_btn = QtWidgets.QPushButton("Remove Icon")
        remove_icon_btn.setObjectName("pinkBtn")
        remove_icon_btn.clicked.connect(self.remove_server_icon)
        
        icon_btns.addWidget(upload_icon_btn)
        icon_btns.addWidget(remove_icon_btn)
        icon_layout.addWidget(self.icon_preview)
        icon_layout.addLayout(icon_btns)
        icon_layout.addStretch()
        gen_layout.addRow("Server Icon (64x64 PNG):", icon_layout)

        self.online_mode_check = QtWidgets.QCheckBox("Enable Online Mode (Premium accounts only)")
        self.online_mode_check.setChecked(self.settings_data.get("online-mode", True))
        gen_layout.addRow(self.online_mode_check)

        self.whitelist_check = QtWidgets.QCheckBox("Enable Whitelist")
        self.whitelist_check.setChecked(self.settings_data.get("white-list", False))
        gen_layout.addRow(self.whitelist_check)

        self.pvp_check = QtWidgets.QCheckBox("Enable PvP")
        self.pvp_check.setChecked(self.settings_data.get("pvp", True))
        gen_layout.addRow(self.pvp_check)

        self.hardcore_check = QtWidgets.QCheckBox("Hardcore Mode")
        self.hardcore_check.setChecked(self.settings_data.get("hardcore", False))
        gen_layout.addRow(self.hardcore_check)

        self.flight_check = QtWidgets.QCheckBox("Allow Flight")
        self.flight_check.setChecked(self.settings_data.get("allow-flight", False))
        gen_layout.addRow(self.flight_check)

        gen_scroll.setWidget(gen_content)
        tab_gen_layout = QtWidgets.QVBoxLayout(tab_general)
        tab_gen_layout.addWidget(gen_scroll)

        # Tab 2: Advanced World Settings
        tab_world = QtWidgets.QWidget()
        self.tabs.addTab(tab_world, "World / Advanced")
        world_scroll = QtWidgets.QScrollArea()
        world_scroll.setWidgetResizable(True)
        world_content = QtWidgets.QWidget()
        world_layout = QtWidgets.QFormLayout(world_content)

        self.level_seed_input = QtWidgets.QLineEdit(self.settings_data.get("level-seed", ""))
        world_layout.addRow("World Seed:", self.level_seed_input)

        self.level_type_input = QtWidgets.QComboBox()
        self.level_type_input.addItems(["default", "flat", "large_biomes", "amplified"])
        self.level_type_input.setCurrentText(self.settings_data.get("level-type", "default"))
        world_layout.addRow("World Type:", self.level_type_input)

        self.view_distance_input = QtWidgets.QSpinBox()
        self.view_distance_input.setRange(3, 32)
        self.view_distance_input.setValue(self.settings_data.get("view-distance", 10))
        world_layout.addRow("View Distance:", self.view_distance_input)

        self.sim_distance_input = QtWidgets.QSpinBox()
        self.sim_distance_input.setRange(3, 32)
        self.sim_distance_input.setValue(self.settings_data.get("simulation-distance", 10))
        world_layout.addRow("Simulation Distance:", self.sim_distance_input)

        self.idle_timeout_input = QtWidgets.QSpinBox()
        self.idle_timeout_input.setRange(0, 1440)
        self.idle_timeout_input.setValue(self.settings_data.get("player-idle-timeout", 0))
        world_layout.addRow("Idle Timeout (min):", self.idle_timeout_input)

        self.max_tick_input = QtWidgets.QSpinBox()
        self.max_tick_input.setRange(-1, 9999999)
        self.max_tick_input.setValue(self.settings_data.get("max-tick-time", 60000))
        world_layout.addRow("Max Tick Time (ms):", self.max_tick_input)

        self.nether_check = QtWidgets.QCheckBox("Allow Nether")
        self.nether_check.setChecked(self.settings_data.get("allow-nether", True))
        world_layout.addRow(self.nether_check)

        self.gen_structures_check = QtWidgets.QCheckBox("Generate Structures")
        self.gen_structures_check.setChecked(self.settings_data.get("generate-structures", True))
        world_layout.addRow(self.gen_structures_check)

        self.spawn_monsters_check = QtWidgets.QCheckBox("Spawn Monsters")
        self.spawn_monsters_check.setChecked(self.settings_data.get("spawn-monsters", True))
        world_layout.addRow(self.spawn_monsters_check)

        self.spawn_animals_check = QtWidgets.QCheckBox("Spawn Animals")
        self.spawn_animals_check.setChecked(self.settings_data.get("spawn-animals", True))
        world_layout.addRow(self.spawn_animals_check)

        self.spawn_npcs_check = QtWidgets.QCheckBox("Spawn NPCs")
        self.spawn_npcs_check.setChecked(self.settings_data.get("spawn-npcs", True))
        world_layout.addRow(self.spawn_npcs_check)

        self.query_check = QtWidgets.QCheckBox("Enable Query")
        self.query_check.setChecked(self.settings_data.get("enable-query", False))
        world_layout.addRow(self.query_check)

        self.rcon_check = QtWidgets.QCheckBox("Enable Rcon")
        self.rcon_check.setChecked(self.settings_data.get("enable-rcon", False))
        world_layout.addRow(self.rcon_check)

        self.force_gm_check = QtWidgets.QCheckBox("Force Gamemode")
        self.force_gm_check.setChecked(self.settings_data.get("force-gamemode", False))
        world_layout.addRow(self.force_gm_check)

        self.prevent_proxy_check = QtWidgets.QCheckBox("Prevent Proxy Connections")
        self.prevent_proxy_check.setChecked(self.settings_data.get("prevent-proxy-connections", False))
        world_layout.addRow(self.prevent_proxy_check)

        self.native_transport_check = QtWidgets.QCheckBox("Use Native Transport")
        self.native_transport_check.setChecked(self.settings_data.get("use-native-transport", True))
        world_layout.addRow(self.native_transport_check)

        self.ram_input = QtWidgets.QSpinBox()
        self.ram_input.setRange(1, 64)
        self.ram_input.setValue(self.settings_data.get("ram_gb", 2))
        self.ram_input.setSuffix(" GB")
        world_layout.addRow("Allocated RAM:", self.ram_input)

        world_scroll.setWidget(world_content)
        tab_world_layout = QtWidgets.QVBoxLayout(tab_world)
        tab_world_layout.addWidget(world_scroll)

        # Tab 3: Whitelist
        tab_wl = QtWidgets.QWidget()
        self.tabs.addTab(tab_wl, "Whitelist")
        tab_wl_layout = QtWidgets.QVBoxLayout(tab_wl)
        tab_wl_layout.addWidget(QtWidgets.QLabel("Whitelist Player Names (one per line):"))
        self.whitelist_text = QtWidgets.QPlainTextEdit()
        wl_list = self.settings_data.get("whitelist-names", [])
        self.whitelist_text.setPlainText("\n".join(wl_list))
        tab_wl_layout.addWidget(self.whitelist_text)

        # Tab 4: Mod Loader (Preload Mods per profile)
        tab_mods = QtWidgets.QWidget()
        self.tabs.addTab(tab_mods, "Profile Mods")
        tab_mods_layout = QtWidgets.QVBoxLayout(tab_mods)
        tab_mods_layout.addWidget(QtWidgets.QLabel("Preloaded mods (.jar) SPECIFIC to this profile:"))
        
        self.mods_list_widget = QtWidgets.QListWidget()
        tab_mods_layout.addWidget(self.mods_list_widget)
        self.populate_profile_mods()

        mods_buttons = QtWidgets.QHBoxLayout()
        add_mod_btn = QtWidgets.QPushButton("+ Add Mod (.jar)")
        add_mod_btn.setObjectName("cyanBtn")
        add_mod_btn.clicked.connect(self.add_mod_jar)
        
        remove_mod_btn = QtWidgets.QPushButton("- Remove Mod")
        remove_mod_btn.setObjectName("pinkBtn")
        remove_mod_btn.clicked.connect(self.remove_mod_jar)

        mods_buttons.addWidget(add_mod_btn)
        mods_buttons.addWidget(remove_mod_btn)
        tab_mods_layout.addLayout(mods_buttons)

        # Tab 5: Plugin Loader (Preload Plugins per profile)
        tab_plugins = QtWidgets.QWidget()
        self.tabs.addTab(tab_plugins, "Profile Plugins")
        tab_plugins_layout = QtWidgets.QVBoxLayout(tab_plugins)
        
        warning_lbl = QtWidgets.QLabel("⚠️ Warning: Make sure the plugins match your server core (e.g. Paper/Spigot)!")
        warning_lbl.setStyleSheet("color: #f7768e; font-weight: bold;")
        tab_plugins_layout.addWidget(warning_lbl)
        
        tab_plugins_layout.addWidget(QtWidgets.QLabel("Preloaded plugins (.jar) SPECIFIC to this profile:"))
        
        self.plugins_list_widget = QtWidgets.QListWidget()
        tab_plugins_layout.addWidget(self.plugins_list_widget)
        self.populate_profile_plugins()

        plugins_buttons = QtWidgets.QHBoxLayout()
        add_plugin_btn = QtWidgets.QPushButton("+ Add Plugin (.jar)")
        add_plugin_btn.setObjectName("cyanBtn")
        add_plugin_btn.clicked.connect(self.add_plugin_jar)
        
        remove_plugin_btn = QtWidgets.QPushButton("- Remove Plugin")
        remove_plugin_btn.setObjectName("pinkBtn")
        remove_plugin_btn.clicked.connect(self.remove_plugin_jar)

        plugins_buttons.addWidget(add_plugin_btn)
        plugins_buttons.addWidget(remove_plugin_btn)
        tab_plugins_layout.addLayout(plugins_buttons)

        # Action Buttons (Save/Cancel)
        btn_layout = QtWidgets.QHBoxLayout()
        save_btn = QtWidgets.QPushButton("Save")
        save_btn.setObjectName("cyanBtn")
        save_btn.clicked.connect(self.save_and_close)
        cancel_btn = QtWidgets.QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(save_btn)
        layout.addLayout(btn_layout)

    def load_icon_preview(self):
        icon_path = os.path.join(self.profile_dir, "server-icon.png")
        if os.path.exists(icon_path):
            self.icon_preview.setPixmap(QtGui.QPixmap(icon_path))
        else:
            self.icon_preview.clear()

    def upload_server_icon(self):
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Select Icon", "", "Image Files (*.png)"
        )
        if file_path:
            img = QtGui.QImage(file_path)
            if not img.isNull():
                scaled = img.scaled(64, 64, QtCore.Qt.IgnoreAspectRatio, QtCore.Qt.SmoothTransformation)
                scaled.save(os.path.join(self.profile_dir, "server-icon.png"), "PNG")
                self.load_icon_preview()

    def remove_server_icon(self):
        icon_path = os.path.join(self.profile_dir, "server-icon.png")
        if os.path.exists(icon_path):
            os.remove(icon_path)
            self.load_icon_preview()

    def populate_versions(self):
        self.version_input.clear()
        templates_dir = os.path.join(BIN_DIR, 'templates')
        if os.path.exists(templates_dir):
            for name in os.listdir(templates_dir):
                if name.endswith('.jar'):
                    self.version_input.addItem(name)
        if self.version_input.count() == 0:
            self.version_input.addItem("server.jar")

    def open_paper_downloader(self):
        diag = DownloadVersionDialog(self)
        diag.exec()
        self.populate_versions()
        if diag.downloaded_jar:
            self.version_input.setCurrentText(diag.downloaded_jar)

    def delete_current_core(self):
        chosen_jar = self.version_input.currentText()
        if not chosen_jar:
            return
        
        reply = QtWidgets.QMessageBox.question(
            self, "Delete Core",
            f"Are you sure you want to delete core '{chosen_jar}' from templates?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        if reply == QtWidgets.QMessageBox.Yes:
            file_path = os.path.join(BIN_DIR, 'templates', chosen_jar)
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except Exception as e:
                    QtWidgets.QMessageBox.critical(self, "Error", f"Could not delete file: {e}")
            self.populate_versions()

    def populate_profile_mods(self):
        self.mods_list_widget.clear()
        if os.path.exists(self.profile_mods_dir):
            for name in os.listdir(self.profile_mods_dir):
                if name.endswith('.jar'):
                    self.mods_list_widget.addItem(name)

    def add_mod_jar(self):
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Select Mod Jar", "", "Minecraft Mod (*.jar)"
        )
        if file_path:
            filename = os.path.basename(file_path)
            shutil.copy2(file_path, os.path.join(self.profile_mods_dir, filename))
            self.populate_profile_mods()

    def remove_mod_jar(self):
        current_item = self.mods_list_widget.currentItem()
        if current_item:
            filename = current_item.text()
            file_path = os.path.join(self.profile_mods_dir, filename)
            if os.path.exists(file_path):
                os.remove(file_path)
            self.populate_profile_mods()

    def populate_profile_plugins(self):
        self.plugins_list_widget.clear()
        if os.path.exists(self.profile_plugins_dir):
            for name in os.listdir(self.profile_plugins_dir):
                if name.endswith('.jar'):
                    self.plugins_list_widget.addItem(name)

    def add_plugin_jar(self):
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Select Plugin Jar", "", "Minecraft Plugin (*.jar)"
        )
        if file_path:
            filename = os.path.basename(file_path)
            shutil.copy2(file_path, os.path.join(self.profile_plugins_dir, filename))
            self.populate_profile_plugins()

    def remove_plugin_jar(self):
        current_item = self.plugins_list_widget.currentItem()
        if current_item:
            filename = current_item.text()
            file_path = os.path.join(self.profile_plugins_dir, filename)
            if os.path.exists(file_path):
                os.remove(file_path)
            self.populate_profile_plugins()

    def save_and_close(self):
        self.settings_data["server-jar"] = self.version_input.currentText()
        self.settings_data["motd"] = self.motd_input.text()
        self.settings_data["max-players"] = self.max_players_input.value()
        self.settings_data["spawn-protection"] = self.spawn_protection_input.value()
        self.settings_data["difficulty"] = self.difficulty_input.currentText()
        self.settings_data["gamemode"] = self.gamemode_input.currentText()
        self.settings_data["online-mode"] = self.online_mode_check.isChecked()
        self.settings_data["white-list"] = self.whitelist_check.isChecked()
        self.settings_data["pvp"] = self.pvp_check.isChecked()
        self.settings_data["hardcore"] = self.hardcore_check.isChecked()
        self.settings_data["allow-flight"] = self.flight_check.isChecked()
        
        self.settings_data["allow-nether"] = self.nether_check.isChecked()
        self.settings_data["level-seed"] = self.level_seed_input.text()
        self.settings_data["level-type"] = self.level_type_input.currentText()
        self.settings_data["view-distance"] = self.view_distance_input.value()
        self.settings_data["simulation-distance"] = self.sim_distance_input.value()
        self.settings_data["player-idle-timeout"] = self.idle_timeout_input.value()
        self.settings_data["max-tick-time"] = self.max_tick_input.value()
        self.settings_data["generate-structures"] = self.gen_structures_check.isChecked()
        self.settings_data["spawn-monsters"] = self.spawn_monsters_check.isChecked()
        self.settings_data["spawn-animals"] = self.spawn_animals_check.isChecked()
        self.settings_data["spawn-npcs"] = self.spawn_npcs_check.isChecked()
        self.settings_data["enable-query"] = self.query_check.isChecked()
        self.settings_data["enable-rcon"] = self.rcon_check.isChecked()
        self.settings_data["force-gamemode"] = self.force_gm_check.isChecked()
        self.settings_data["prevent-proxy-connections"] = self.prevent_proxy_check.isChecked()
        self.settings_data["use-native-transport"] = self.native_transport_check.isChecked()
        
        self.settings_data["ram_gb"] = self.ram_input.value()

        names = [line.strip() for line in self.whitelist_text.toPlainText().split("\n") if line.strip()]
        self.settings_data["whitelist-names"] = names

        self.accept()


class LoadSaveDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Load Save")
        self.resize(400, 350)
        self.selected_save = None
        self.init_ui()

    def init_ui(self):
        layout = QtWidgets.QVBoxLayout(self)

        title = QtWidgets.QLabel("SELECT A SERVER SAVE")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #bb9af3; margin-bottom: 10px;")
        layout.addWidget(title)

        self.list_widget = QtWidgets.QListWidget()
        layout.addWidget(self.list_widget)
        self.populate_saves()

        btn_layout = QtWidgets.QHBoxLayout()
        load_btn = QtWidgets.QPushButton("Load")
        load_btn.setObjectName("cyanBtn")
        load_btn.clicked.connect(self.load_selected)
        
        delete_btn = QtWidgets.QPushButton("Delete")
        delete_btn.setObjectName("pinkBtn")
        delete_btn.clicked.connect(self.delete_selected)

        cancel_btn = QtWidgets.QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(delete_btn)
        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(load_btn)
        layout.addLayout(btn_layout)

    def populate_saves(self):
        self.list_widget.clear()
        
        # Add default option at the very top
        default_item = QtWidgets.QListWidgetItem("🌱 [ New / Default Server ]")
        self.list_widget.addItem(default_item)
        
        if os.path.exists(SAVES_DIR):
            for name in os.listdir(SAVES_DIR):
                path = os.path.join(SAVES_DIR, name)
                if os.path.isdir(path):
                    self.list_widget.addItem(name)

    def load_selected(self):
        current_item = self.list_widget.currentItem()
        if current_item:
            text = current_item.text()
            if text == "🌱 [ New / Default Server ]":
                self.selected_save = None
            else:
                self.selected_save = text
            self.accept()
        else:
            QtWidgets.QMessageBox.warning(self, "Warning", "Select a save.")

    def delete_selected(self):
        current_item = self.list_widget.currentItem()
        if current_item:
            name = current_item.text()
            if name == "🌱 [ New / Default Server ]":
                QtWidgets.QMessageBox.warning(self, "Warning", "Cannot delete the default server option.")
                return
            reply = QtWidgets.QMessageBox.question(
                self, "Confirm Delete",
                f"Are you sure you want to permanently delete the save '{name}'?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )
            if reply == QtWidgets.QMessageBox.Yes:
                shutil.rmtree(os.path.join(SAVES_DIR, name), ignore_errors=True)
                self.populate_saves()


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.global_config = {}
        self.active_profile = "default"
        self.profile_settings = {}
        self.active_save = None
        self.theme = "dark"
        
        self.playit_process = None
        self.server_process = None
        self.log_threads = []

        self.init_directories()
        self.load_global_config()
        self.load_profile_settings()
        
        self.setWindowTitle("MineItGG")
        self.resize(920, 680)
        self.apply_theme()
        
        self.init_ui()

        # Fade in window on startup
        self.setWindowOpacity(0.0)
        self.fade_in_window()

    def fade_in_window(self):
        self.win_anim = QtCore.QPropertyAnimation(self, b"windowOpacity")
        self.win_anim.setDuration(400)
        self.win_anim.setStartValue(0.0)
        self.win_anim.setEndValue(1.0)
        self.win_anim.start()

    def init_directories(self):
        os.makedirs(APP_DIR, exist_ok=True)
        os.makedirs(BIN_DIR, exist_ok=True)
        os.makedirs(SAVES_DIR, exist_ok=True)
        os.makedirs(PROFILES_DIR, exist_ok=True)
        os.makedirs(os.path.join(PROFILES_DIR, 'default', 'mods'), exist_ok=True)

        self.extract_resources()

    def extract_resources(self):
        src_playit = os.path.join(BUNDLE_DIR, 'playit.exe')
        dest_playit = os.path.join(BIN_DIR, 'playit.exe')
        if os.path.exists(src_playit):
            if not os.path.exists(dest_playit) or os.path.getsize(src_playit) != os.path.getsize(dest_playit):
                try:
                    shutil.copy2(src_playit, dest_playit)
                except Exception as e:
                    print(f"Error copying playit.exe: {e}")

        src_java = os.path.join(BUNDLE_DIR, 'java')
        dest_java = os.path.join(BIN_DIR, 'java')
        if os.path.exists(src_java) and os.path.isdir(src_java):
            java_exe_path = os.path.join(dest_java, 'bin', 'java.exe')
            if not os.path.exists(java_exe_path):
                try:
                    if os.path.exists(dest_java):
                        shutil.rmtree(dest_java, ignore_errors=True)
                    shutil.copytree(src_java, dest_java)
                except Exception as e:
                    print(f"Error copying java directory: {e}")

        src_templates = os.path.join(BUNDLE_DIR, 'templates')
        dest_templates = os.path.join(BIN_DIR, 'templates')
        if os.path.exists(src_templates) and os.path.isdir(src_templates):
            if not os.path.exists(dest_templates):
                try:
                    shutil.copytree(src_templates, dest_templates)
                except Exception as e:
                    print(f"Error copying templates: {e}")

    def load_global_config(self):
        if os.path.exists(GLOBAL_CONFIG_FILE):
            try:
                with open(GLOBAL_CONFIG_FILE, 'r', encoding='utf-8') as f:
                    self.global_config = json.load(f)
                self.active_profile = self.global_config.get("active_profile", "default")
                self.theme = self.global_config.get("theme", "dark")
            except Exception:
                self.active_profile = "default"
                self.theme = "dark"
        else:
            self.active_profile = "default"
            self.theme = "dark"
            self.save_global_config()

    def save_global_config(self):
        self.global_config["active_profile"] = self.active_profile
        self.global_config["theme"] = self.theme
        try:
            with open(GLOBAL_CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.global_config, f, indent=4)
        except Exception as e:
            print(f"Error saving global config: {e}")

    def load_profile_settings(self):
        profile_file = os.path.join(PROFILES_DIR, self.active_profile, 'settings.json')
        if os.path.exists(profile_file):
            try:
                with open(profile_file, 'r', encoding='utf-8') as f:
                    self.profile_settings = json.load(f)
            except Exception:
                self.profile_settings = self.get_default_settings()
        else:
            self.profile_settings = self.get_default_settings()
            self.save_profile_settings()

    def save_profile_settings(self):
        profile_dir = os.path.join(PROFILES_DIR, self.active_profile)
        os.makedirs(profile_dir, exist_ok=True)
        profile_file = os.path.join(profile_dir, 'settings.json')
        try:
            with open(profile_file, 'w', encoding='utf-8') as f:
                json.dump(self.profile_settings, f, indent=4)
        except Exception as e:
            print(f"Error saving profile settings: {e}")

    def get_default_settings(self):
        return {
            "server-jar": "server.jar",
            "motd": "A Minecraft Server powered by MineItGG",
            "max-players": 20,
            "spawn-protection": 16,
            "difficulty": "easy",
            "gamemode": "survival",
            "online-mode": True,
            "white-list": False,
            "pvp": True,
            "hardcore": False,
            "allow-flight": False,
            "allow-nether": True,
            "level-seed": "",
            "level-type": "default",
            "view-distance": 10,
            "simulation-distance": 10,
            "player-idle-timeout": 0,
            "max-tick-time": 60000,
            "generate-structures": True,
            "spawn-monsters": True,
            "spawn-animals": True,
            "spawn-npcs": True,
            "enable-query": False,
            "enable-rcon": False,
            "force-gamemode": False,
            "prevent-proxy-connections": False,
            "use-native-transport": True,
            "ram_gb": 2,
            "whitelist-names": []
        }

    def init_ui(self):
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QtWidgets.QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Header controls
        header_layout = QtWidgets.QHBoxLayout()
        
        self.settings_btn = QtWidgets.QPushButton("⚙ Settings")
        self.settings_btn.setObjectName("cyanBtn")
        self.settings_btn.setFixedSize(120, 40)
        self.settings_btn.clicked.connect(self.open_settings)
        header_layout.addWidget(self.settings_btn, alignment=QtCore.Qt.AlignLeft)

        # Profile selection widget in header
        profile_layout = QtWidgets.QHBoxLayout()
        profile_layout.setSpacing(5)
        self.profile_label = QtWidgets.QLabel("Profile:")
        self.profile_label.setStyleSheet("font-weight: bold; color: #bb9af3;")
        self.profile_combo = QtWidgets.QComboBox()
        self.profile_combo.setFixedWidth(130)
        self.populate_profiles_dropdown()
        self.profile_combo.currentTextChanged.connect(self.switch_profile)
        
        add_profile_btn = QtWidgets.QPushButton("+")
        add_profile_btn.setFixedSize(30, 30)
        add_profile_btn.setObjectName("cyanBtn")
        add_profile_btn.clicked.connect(self.create_new_profile)

        del_profile_btn = QtWidgets.QPushButton("-")
        del_profile_btn.setFixedSize(30, 30)
        del_profile_btn.setObjectName("pinkBtn")
        del_profile_btn.clicked.connect(self.delete_current_profile)

        profile_layout.addWidget(self.profile_label)
        profile_layout.addWidget(self.profile_combo)
        profile_layout.addWidget(add_profile_btn)
        profile_layout.addWidget(del_profile_btn)
        header_layout.addLayout(profile_layout)

        # Theme toggle button in header
        self.theme_toggle_btn = QtWidgets.QPushButton()
        self.theme_toggle_btn.setFixedSize(50, 40)
        self.theme_toggle_btn.clicked.connect(self.toggle_theme_animated)
        self.update_theme_toggle_btn_text()
        header_layout.addWidget(self.theme_toggle_btn)

        self.title_lbl = QtWidgets.QLabel("MineItGG")
        self.title_lbl.setObjectName("titleLabel")
        header_layout.addWidget(self.title_lbl, alignment=QtCore.Qt.AlignRight)
        main_layout.addLayout(header_layout)

        self.stacked_widget = QtWidgets.QStackedWidget()
        main_layout.addWidget(self.stacked_widget)

        self.menu_page = QtWidgets.QWidget()
        menu_layout = QtWidgets.QVBoxLayout(self.menu_page)
        menu_layout.setAlignment(QtCore.Qt.AlignCenter)
        menu_layout.setSpacing(25)

        self.load_status_label = QtWidgets.QLabel("Active Server: Template (New)")
        self.load_status_label.setStyleSheet("color: #7dcfff; font-weight: bold; font-size: 16px; margin-bottom: 10px;")
        self.load_status_label.setAlignment(QtCore.Qt.AlignCenter)
        menu_layout.addWidget(self.load_status_label)
        self.update_load_status_label()

        self.start_btn = QtWidgets.QPushButton("START SERVER")
        self.start_btn.setObjectName("cyanBtn")
        self.start_btn.setFixedSize(280, 60)
        self.start_btn.setStyleSheet("font-size: 18px;")
        self.start_btn.clicked.connect(self.start_server)
        menu_layout.addWidget(self.start_btn, alignment=QtCore.Qt.AlignCenter)

        self.load_btn = QtWidgets.QPushButton("LOAD SAVE")
        self.load_btn.setFixedSize(280, 60)
        self.load_btn.setStyleSheet("font-size: 18px;")
        self.load_btn.clicked.connect(self.open_load)
        menu_layout.addWidget(self.load_btn, alignment=QtCore.Qt.AlignCenter)

        self.stacked_widget.addWidget(self.menu_page)

        self.console_page = QtWidgets.QWidget()
        console_layout = QtWidgets.QVBoxLayout(self.console_page)

        status_header = QtWidgets.QHBoxLayout()
        self.status_label = QtWidgets.QLabel("Status: Starting Server & Tunnel...")
        self.status_label.setStyleSheet("font-weight: bold; color: #7dcfff; font-size: 16px;")
        status_header.addWidget(self.status_label)
        console_layout.addLayout(status_header)

        self.console_log = QtWidgets.QPlainTextEdit()
        self.console_log.setReadOnly(True)
        self.console_log.setStyleSheet("background-color: #1f2335; border: 1px solid #7dcfff; font-family: Consolas, monospace;")
        console_layout.addWidget(self.console_log)

        cmd_layout = QtWidgets.QHBoxLayout()
        self.cmd_input = QtWidgets.QLineEdit()
        self.cmd_input.setPlaceholderText("Enter server command here...")
        self.cmd_input.returnPressed.connect(self.send_server_command)
        
        self.send_btn = QtWidgets.QPushButton("Send")
        self.send_btn.setObjectName("cyanBtn")
        self.send_btn.setFixedWidth(100)
        self.send_btn.clicked.connect(self.send_server_command)
        
        cmd_layout.addWidget(self.cmd_input)
        cmd_layout.addWidget(self.send_btn)
        console_layout.addLayout(cmd_layout)

        run_controls = QtWidgets.QHBoxLayout()
        self.stop_btn = QtWidgets.QPushButton("STOP (Wipe Server)")
        self.stop_btn.setObjectName("pinkBtn")
        self.stop_btn.setFixedHeight(50)
        self.stop_btn.clicked.connect(self.stop_server_action)

        self.save_stop_btn = QtWidgets.QPushButton("SAVE & STOP")
        self.save_stop_btn.setObjectName("cyanBtn")
        self.save_stop_btn.setFixedHeight(50)
        self.save_stop_btn.clicked.connect(self.save_and_stop_action)

        run_controls.addWidget(self.stop_btn)
        run_controls.addWidget(self.save_stop_btn)
        console_layout.addLayout(run_controls)

        self.stacked_widget.addWidget(self.console_page)

    def apply_theme(self):
        if self.theme == "dark":
            self.setStyleSheet(VIBRANT_DARK_STYLE)
        else:
            self.setStyleSheet(VIBRANT_LIGHT_STYLE)

    def switch_page_animated(self, index):
        self.page_fade_effect = QtWidgets.QGraphicsOpacityEffect(self.stacked_widget)
        self.stacked_widget.setGraphicsEffect(self.page_fade_effect)
        
        self.page_anim = QtCore.QPropertyAnimation(self.page_fade_effect, b"opacity")
        self.page_anim.setDuration(200)
        self.page_anim.setStartValue(1.0)
        self.page_anim.setEndValue(0.0)
        
        def on_fade_out():
            self.stacked_widget.setCurrentIndex(index)
            self.page_in_anim = QtCore.QPropertyAnimation(self.page_fade_effect, b"opacity")
            self.page_in_anim.setDuration(200)
            self.page_in_anim.setStartValue(0.0)
            self.page_in_anim.setEndValue(1.0)
            def clear_effect():
                self.stacked_widget.setGraphicsEffect(None)
            self.page_in_anim.finished.connect(clear_effect)
            self.page_in_anim.start()
            
        self.page_anim.finished.connect(on_fade_out)
        self.page_anim.start()

    def toggle_theme_animated(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        self.save_global_config()

        # Smooth Opacity Transition using QGraphicsOpacityEffect
        self.fade_effect = QtWidgets.QGraphicsOpacityEffect(self.centralWidget())
        self.centralWidget().setGraphicsEffect(self.fade_effect)

        self.fade_anim = QtCore.QPropertyAnimation(self.fade_effect, b"opacity")
        self.fade_anim.setDuration(180)
        self.fade_anim.setStartValue(1.0)
        self.fade_anim.setEndValue(0.1)

        def apply_and_fade_in():
            self.apply_theme()
            self.update_theme_toggle_btn_text()
            
            self.fade_in_anim = QtCore.QPropertyAnimation(self.fade_effect, b"opacity")
            self.fade_in_anim.setDuration(180)
            self.fade_in_anim.setStartValue(0.1)
            self.fade_in_anim.setEndValue(1.0)
            
            def clear_effect():
                self.centralWidget().setGraphicsEffect(None)
                
            self.fade_in_anim.finished.connect(clear_effect)
            self.fade_in_anim.start()

        self.fade_anim.finished.connect(apply_and_fade_in)
        self.fade_anim.start()

    def update_theme_toggle_btn_text(self):
        if self.theme == "dark":
            self.theme_toggle_btn.setText("🌙")
        else:
            self.theme_toggle_btn.setText("☀️")

    def populate_profiles_dropdown(self):
        self.profile_combo.blockSignals(True)
        self.profile_combo.clear()
        if os.path.exists(PROFILES_DIR):
            for name in os.listdir(PROFILES_DIR):
                if os.path.isdir(os.path.join(PROFILES_DIR, name)):
                    self.profile_combo.addItem(name)
        if self.profile_combo.count() == 0:
            self.profile_combo.addItem("default")
        self.profile_combo.setCurrentText(self.active_profile)
        self.profile_combo.blockSignals(False)

    def switch_profile(self, name):
        if not name:
            return
        self.active_profile = name
        self.save_global_config()
        self.load_profile_settings()
        self.active_save = None
        self.update_load_status_label()

    def update_load_status_label(self):
        if self.active_save:
            self.load_status_label.setText(f"Active Server: {self.active_save} (Ready)")
        else:
            self.load_status_label.setText("Active Server: Template (New)")

    def create_new_profile(self):
        name, ok = QtWidgets.QInputDialog.getText(
            self, "New Profile", "Enter profile name:"
        )
        if ok and name.strip():
            clean_name = "".join([c for c in name if c.isalnum() or c in ('_', '-')]).strip()
            if clean_name:
                p_dir = os.path.join(PROFILES_DIR, clean_name)
                os.makedirs(os.path.join(p_dir, 'mods'), exist_ok=True)
                default_set = self.get_default_settings()
                with open(os.path.join(p_dir, 'settings.json'), 'w', encoding='utf-8') as f:
                    json.dump(default_set, f, indent=4)
                
                self.active_profile = clean_name
                self.populate_profiles_dropdown()
                self.switch_profile(clean_name)

    def delete_current_profile(self):
        if self.active_profile == "default":
            QtWidgets.QMessageBox.warning(self, "Warning", "Cannot delete the default profile.")
            return
        reply = QtWidgets.QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete profile '{self.active_profile}' (including its custom mods)?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        if reply == QtWidgets.QMessageBox.Yes:
            p_dir = os.path.join(PROFILES_DIR, self.active_profile)
            shutil.rmtree(p_dir, ignore_errors=True)
            self.active_profile = "default"
            self.populate_profiles_dropdown()
            self.switch_profile("default")

    def open_settings(self):
        diag = SettingsDialog(self, self.active_profile, self.profile_settings)
        if diag.exec() == QtWidgets.QDialog.Accepted:
            self.save_profile_settings()

    def open_load(self):
        diag = LoadSaveDialog(self)
        if diag.exec() == QtWidgets.QDialog.Accepted:
            self.active_save = diag.selected_save
            self.update_load_status_label()

    def append_log(self, text):
        self.console_log.appendPlainText(text)
        scrollbar = self.console_log.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def start_server(self):
        self.switch_page_animated(1)
        self.settings_btn.setEnabled(False)
        self.profile_combo.setEnabled(False)
        self.theme_toggle_btn.setEnabled(False)
        self.console_log.clear()
        self.status_label.setText("Status: Starting Server & Tunnel...")
        self.append_log("[MineItGG] Initializing Server workspace...")

        try:
            if os.path.exists(ACTIVE_SERVER_DIR):
                shutil.rmtree(ACTIVE_SERVER_DIR, ignore_errors=True)
            os.makedirs(ACTIVE_SERVER_DIR, exist_ok=True)

            templates_dir = os.path.join(BIN_DIR, 'templates')
            if not os.path.exists(templates_dir):
                self.append_log("[MineItGG] Error: Templates directory missing in local app data!")
                self.restore_menu_ui()
                return

            shutil.copy2(os.path.join(templates_dir, 'eula.txt'), os.path.join(ACTIVE_SERVER_DIR, 'eula.txt'))
            
            chosen_jar = self.profile_settings.get("server-jar", "server.jar")
            src_jar = os.path.join(templates_dir, chosen_jar)
            if not os.path.exists(src_jar):
                src_jar = os.path.join(templates_dir, 'server.jar')
                self.append_log(f"[MineItGG] Chosen version jar '{chosen_jar}' missing, falling back to 'server.jar'...")
            
            shutil.copy2(src_jar, os.path.join(ACTIVE_SERVER_DIR, 'server.jar'))

            # Copy Server Icon if exists in profile
            profile_icon = os.path.join(PROFILES_DIR, self.active_profile, "server-icon.png")
            if os.path.exists(profile_icon):
                shutil.copy2(profile_icon, os.path.join(ACTIVE_SERVER_DIR, "server-icon.png"))

            if self.active_save:
                save_path = os.path.join(SAVES_DIR, self.active_save)
                if os.path.exists(save_path):
                    self.append_log(f"[MineItGG] Loading save contents from '{self.active_save}'...")
                    for item in os.listdir(save_path):
                        s = os.path.join(save_path, item)
                        d = os.path.join(ACTIVE_SERVER_DIR, item)
                        if os.path.isdir(s):
                            shutil.copytree(s, d, dirs_exist_ok=True)
                        else:
                            shutil.copy2(s, d)

            if not self.active_save:
                # Copy mods
                mods_dest_dir = os.path.join(ACTIVE_SERVER_DIR, 'mods')
                profile_mods_src = os.path.join(PROFILES_DIR, self.active_profile, 'mods')
                if os.path.exists(profile_mods_src) and len(os.listdir(profile_mods_src)) > 0:
                    os.makedirs(mods_dest_dir, exist_ok=True)
                    self.append_log(f"[MineItGG] Copying mods from profile '{self.active_profile}'...")
                    for item in os.listdir(profile_mods_src):
                        if item.endswith('.jar'):
                            shutil.copy2(os.path.join(profile_mods_src, item), os.path.join(mods_dest_dir, item))

                # Copy plugins
                plugins_dest_dir = os.path.join(ACTIVE_SERVER_DIR, 'plugins')
                profile_plugins_src = os.path.join(PROFILES_DIR, self.active_profile, 'plugins')
                if os.path.exists(profile_plugins_src) and len(os.listdir(profile_plugins_src)) > 0:
                    os.makedirs(plugins_dest_dir, exist_ok=True)
                    self.append_log(f"[MineItGG] Copying plugins from profile '{self.active_profile}'...")
                    for item in os.listdir(profile_plugins_src):
                        if item.endswith('.jar'):
                            shutil.copy2(os.path.join(profile_plugins_src, item), os.path.join(plugins_dest_dir, item))

            self.write_properties()

            # Start PlayIt
            self.append_log("[MineItGG] Starting PlayIt.gg Tunnel...")
            playit_exe = os.path.join(BIN_DIR, 'playit.exe')
            if not os.path.exists(playit_exe):
                self.append_log("[MineItGG] Error: playit.exe not found!")
                self.restore_menu_ui()
                return
            
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = subprocess.SW_HIDE
            self.playit_process = subprocess.Popen(
                [playit_exe],
                cwd=BIN_DIR,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                stdin=subprocess.PIPE,
                startupinfo=startupinfo
            )
            self.playit_reader = LogReaderThread(self.playit_process, "PlayIt")
            self.playit_reader.log_signal.connect(self.append_log)
            self.playit_reader.start()

            # Start Java Server
            self.append_log("[MineItGG] Starting Java Server process...")
            java_bin = os.path.join(BIN_DIR, 'java', 'bin', 'java.exe')
            if not os.path.exists(java_bin):
                self.append_log("[MineItGG] Warning: JDK not found in app folder, falling back to system 'java'...")
                java_bin = 'java'

            ram = self.profile_settings.get("ram_gb", 2)
            server_cmd = [
                java_bin,
                f"-Xms{ram}G",
                f"-Xmx{ram}G",
                "-jar",
                "server.jar",
                "nogui"
            ]

            self.server_process = subprocess.Popen(
                server_cmd,
                cwd=ACTIVE_SERVER_DIR,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                stdin=subprocess.PIPE,
                startupinfo=startupinfo
            )
            self.server_reader = LogReaderThread(self.server_process, "Server")
            self.server_reader.log_signal.connect(self.append_log)
            self.server_reader.start()

            self.status_label.setText("Status: Server Running | Tunnel Active (25565)")
        
        except Exception as e:
            self.append_log(f"[MineItGG] Exception starting server: {e}")
            self.restore_menu_ui()

    def write_properties(self):
        props_path = os.path.join(ACTIVE_SERVER_DIR, 'server.properties')
        props = {
            "max-players": str(self.profile_settings.get("max-players", 20)),
            "spawn-protection": str(self.profile_settings.get("spawn-protection", 16)),
            "difficulty": self.profile_settings.get("difficulty", "easy"),
            "gamemode": self.profile_settings.get("gamemode", "survival"),
            "online-mode": str(self.profile_settings.get("online-mode", True)).lower(),
            "white-list": str(self.profile_settings.get("white-list", False)).lower(),
            "pvp": str(self.profile_settings.get("pvp", True)).lower(),
            "hardcore": str(self.profile_settings.get("hardcore", False)).lower(),
            "allow-flight": str(self.profile_settings.get("allow-flight", False)).lower(),
            
            "allow-nether": str(self.profile_settings.get("allow-nether", True)).lower(),
            "level-seed": self.profile_settings.get("level-seed", ""),
            "level-type": self.profile_settings.get("level-type", "default"),
            "view-distance": str(self.profile_settings.get("view-distance", 10)),
            "simulation-distance": str(self.profile_settings.get("simulation-distance", 10)),
            "player-idle-timeout": str(self.profile_settings.get("player-idle-timeout", 0)),
            "max-tick-time": str(self.profile_settings.get("max-tick-time", 60000)),
            "generate-structures": str(self.profile_settings.get("generate-structures", True)).lower(),
            "spawn-monsters": str(self.profile_settings.get("spawn-monsters", True)).lower(),
            "spawn-animals": str(self.profile_settings.get("spawn-animals", True)).lower(),
            "spawn-npcs": str(self.profile_settings.get("spawn-npcs", True)).lower(),
            "enable-query": str(self.profile_settings.get("enable-query", False)).lower(),
            "enable-rcon": str(self.profile_settings.get("enable-rcon", False)).lower(),
            "force-gamemode": str(self.profile_settings.get("force-gamemode", False)).lower(),
            "prevent-proxy-connections": str(self.profile_settings.get("prevent-proxy-connections", False)).lower(),
            "use-native-transport": str(self.profile_settings.get("use-native-transport", True)).lower(),
            
            "motd": self.profile_settings.get("motd", "A Minecraft Server powered by MineItGG"),
            "server-port": "25565"
        }

        existing_props = {}
        if os.path.exists(props_path):
            try:
                with open(props_path, 'r', encoding='utf-8') as f:
                    for line in f:
                        if line.strip() and not line.startswith('#') and '=' in line:
                            k, v = line.strip().split('=', 1)
                            existing_props[k] = v
            except Exception:
                pass

        existing_props.update(props)

        with open(props_path, 'w', encoding='utf-8') as f:
            f.write("# Generated by MineItGG\n")
            for k, v in existing_props.items():
                f.write(f"{k}={v}\n")

        wl_path = os.path.join(ACTIVE_SERVER_DIR, 'whitelist.json')
        names = self.profile_settings.get("whitelist-names", [])
        wl_data = []
        for name in names:
            wl_data.append({"name": name, "uuid": ""})
        
        with open(wl_path, 'w', encoding='utf-8') as f:
            json.dump(wl_data, f, indent=4)

    def send_server_command(self):
        cmd = self.cmd_input.text().strip()
        if not cmd:
            return
        self.cmd_input.clear()
        if self.server_process and self.server_process.poll() is None:
            self.append_log(f"[MineItGG Command] > {cmd}")
            try:
                self.server_process.stdin.write((cmd + "\n").encode('utf-8'))
                self.server_process.stdin.flush()
            except Exception as e:
                self.append_log(f"[MineItGG] Error sending command: {e}")

    def terminate_processes(self, stop_command=True):
        self.append_log("[MineItGG] Stopping server and tunnel...")
        if self.server_process and self.server_process.poll() is None:
            if stop_command:
                try:
                    self.server_process.stdin.write(b"stop\n")
                    self.server_process.stdin.flush()
                    self.server_process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    self.append_log("[MineItGG] Server shutdown timed out. Terminating process...")
                    self.server_process.terminate()
                except Exception:
                    self.server_process.terminate()
            else:
                self.server_process.terminate()

        if self.playit_process and self.playit_process.poll() is None:
            self.playit_process.terminate()
            try:
                self.playit_process.wait(timeout=3)
            except Exception:
                pass

        self.playit_process = None
        self.server_process = None

    def restore_menu_ui(self):
        self.switch_page_animated(0)
        self.settings_btn.setEnabled(True)
        self.profile_combo.setEnabled(True)
        self.theme_toggle_btn.setEnabled(True)

    def stop_server_action(self):
        self.terminate_processes()
        self.append_log("[MineItGG] Cleaning up temporary server files...")
        try:
            shutil.rmtree(ACTIVE_SERVER_DIR, ignore_errors=True)
        except Exception as e:
            self.append_log(f"[MineItGG] Error cleaning server folder: {e}")

        self.restore_menu_ui()

    def save_and_stop_action(self):
        default_name = self.active_save or "MyServer"
        name, ok = QtWidgets.QInputDialog.getText(
            self, "Save Server",
            "Enter save name (letters, numbers, underscores only):",
            text=default_name
        )
        if not ok or not name.strip():
            return

        clean_name = "".join([c for c in name if c.isalnum() or c in ('_', '-')]).strip()
        if not clean_name:
            QtWidgets.QMessageBox.warning(self, "Warning", "The name contained invalid characters.")
            return

        self.terminate_processes()

        save_path = os.path.join(SAVES_DIR, clean_name)
        self.append_log(f"[MineItGG] Creating save '{clean_name}' at {save_path}...")
        try:
            if os.path.exists(save_path):
                reply = QtWidgets.QMessageBox.question(
                    self, "Save Server",
                    f"Save '{clean_name}' already exists. Overwrite?",
                    QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
                )
                if reply == QtWidgets.QMessageBox.No:
                    self.append_log("[MineItGG] Save cancelled.")
                    self.restore_menu_ui()
                    return
                shutil.rmtree(save_path, ignore_errors=True)

            os.makedirs(save_path, exist_ok=True)
            
            for item in os.listdir(ACTIVE_SERVER_DIR):
                s = os.path.join(ACTIVE_SERVER_DIR, item)
                d = os.path.join(save_path, item)
                if os.path.isdir(s):
                    shutil.copytree(s, d)
                else:
                    shutil.copy2(s, d)

            self.append_log("[MineItGG] Save created successfully!")
            shutil.rmtree(ACTIVE_SERVER_DIR, ignore_errors=True)
            self.active_save = clean_name
            self.update_load_status_label()

        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error saving server: {e}")
            self.append_log(f"[MineItGG] Save error: {e}")

        self.restore_menu_ui()

    def closeEvent(self, event):
        if self.server_process or self.playit_process:
            self.terminate_processes()
        event.accept()


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
