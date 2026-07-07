import os
import sys
import json
import subprocess
import urllib.request
import ssl
from PySide6 import QtCore, QtGui, QtWidgets

# CONFIGURATION - Set your GitHub repository here
GITHUB_OWNER = "uberx0"  # Update this with your GitHub username
GITHUB_REPO = "mineitgg"  # Update this with your repository name

# Bypass SSL verification
SSL_CONTEXT = ssl._create_unverified_context()

DARK_STYLE = """
QWidget {
    background-color: #1a1b26;
    color: #c0caf5;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 14px;
}

QLabel {
    color: #c0caf5;
}

QLabel#titleLabel {
    font-size: 22px;
    font-weight: bold;
    color: #7dcfff;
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

QPushButton {
    background-color: #24283b;
    border: 2px solid #bb9af3;
    border-radius: 6px;
    padding: 6px 12px;
    font-weight: bold;
    color: #bb9af3;
}

QPushButton:hover {
    background-color: #bb9af3;
    color: #1a1b26;
}
"""

class UpdateThread(QtCore.QThread):
    progress_signal = QtCore.Signal(int)
    status_signal = QtCore.Signal(str)
    finished_signal = QtCore.Signal(bool, str)

    def run(self):
        local_exe = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "MineItGG.exe")
        
        # Don't overwrite ourselves if bootstrapper is named MineItGG.exe
        if os.path.basename(sys.argv[0]).lower() == "mineitgg.exe":
            local_exe = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "MineItGG_main.exe")

        self.status_signal.emit("Checking for updates...")
        
        try:
            # Query GitHub Releases API
            url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/releases/latest"
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            
            with urllib.request.urlopen(req, context=SSL_CONTEXT) as response:
                release_data = json.loads(response.read().decode('utf-8'))
                
            assets = release_data.get("assets", [])
            download_url = None
            remote_size = 0
            
            for asset in assets:
                if asset.get("name", "").endswith(".exe") and "launcher" not in asset.get("name", "").lower():
                    download_url = asset.get("browser_download_url")
                    remote_size = asset.get("size", 0)
                    break
                    
            if not download_url:
                self.status_signal.emit("No application release found on GitHub.")
                QtCore.QThread.sleep(1)
                self.launch_local(local_exe)
                return

            # Check if local exists and compare size (simple check)
            if os.path.exists(local_exe):
                local_size = os.path.getsize(local_exe)
                if local_size == remote_size:
                    self.status_signal.emit("Already up to date. Launching...")
                    QtCore.QThread.sleep(1)
                    self.launch_local(local_exe)
                    return
            
            # Download new version
            self.status_signal.emit("Downloading latest update...")
            dl_req = urllib.request.Request(download_url, headers={'User-Agent': 'Mozilla/5.0'})
            
            with urllib.request.urlopen(dl_req, context=SSL_CONTEXT) as dl_resp:
                downloaded = 0
                block_size = 8192
                temp_file = local_exe + ".tmp"
                
                with open(temp_file, 'wb') as f:
                    while True:
                        buffer = dl_resp.read(block_size)
                        if not buffer:
                            break
                        downloaded += len(buffer)
                        f.write(buffer)
                        if remote_size > 0:
                            percent = int(downloaded * 100 / remote_size)
                            self.progress_signal.emit(percent)
                
                if os.path.exists(local_exe):
                    try:
                        os.remove(local_exe)
                    except Exception:
                        pass
                
                os.rename(temp_file, local_exe)
                
            self.status_signal.emit("Update complete! Launching...")
            QtCore.QThread.sleep(1)
            self.launch_local(local_exe)
            
        except Exception as e:
            self.status_signal.emit(f"Update failed or repository is offline.")
            print(f"Error during bootstrap update: {e}")
            QtCore.QThread.sleep(1)
            self.launch_local(local_exe)

    def launch_local(self, path):
        if os.path.exists(path):
            try:
                subprocess.Popen([path], creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0)
                self.finished_signal.emit(True, "")
            except Exception as e:
                self.finished_signal.emit(False, f"Failed to launch: {e}")
        else:
            self.finished_signal.emit(False, "Main executable not found locally.")


class BootstrapperWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MineItGG Launcher")
        self.resize(400, 160)
        self.setStyleSheet(DARK_STYLE)
        
        # Center on screen
        qr = self.frameGeometry()
        cp = QtGui.QGuiApplication.primaryScreen().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

        self.init_ui()
        
        self.setWindowOpacity(0.0)
        self.fade_in()
        
        # Start update process
        self.update_thread = UpdateThread()
        self.update_thread.progress_signal.connect(self.progress_bar.setValue)
        self.update_thread.status_signal.connect(self.status_label.setText)
        self.update_thread.finished_signal.connect(self.update_finished)
        self.update_thread.start()

    def init_ui(self):
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QtWidgets.QLabel("MineItGG Updater")
        title.setObjectName("titleLabel")
        title.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(title)

        self.status_label = QtWidgets.QLabel("Initializing...")
        self.status_label.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(self.status_label)

        self.progress_bar = QtWidgets.QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        layout.addWidget(self.progress_bar)

    def fade_in(self):
        self.anim = QtCore.QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(300)
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(1.0)
        self.anim.start()

    def update_finished(self, success, message):
        if success:
            QtWidgets.QApplication.quit()
        else:
            QtWidgets.QMessageBox.critical(self, "Launch Error", message)
            QtWidgets.QApplication.quit()


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = BootstrapperWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
