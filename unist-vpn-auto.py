#!/usr/bin/env python3
import sys
import subprocess
from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile
from PyQt6.QtCore import QUrl

VPN_URL = "https://vpn.unist.ac.kr"
COOKIE_NAME = "DSID"

class VPNLoginWindow(QWebEngineView):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("UNIST VPN Login")
        self.resize(900, 700)

        profile = QWebEngineProfile.defaultProfile()
        cookie_store = profile.cookieStore()
        cookie_store.cookieAdded.connect(self.on_cookie)

        self.load(QUrl(VPN_URL))
        self.show()

    def on_cookie(self, cookie):
        name = bytes(cookie.name()).decode()
        if name == COOKIE_NAME:
            value = bytes(cookie.value()).decode()
            print(f"DSID acquired. Connecting to VPN...")
            self.close()
            QApplication.quit()
            subprocess.run([
                "sudo", "openconnect",
                "--protocol=nc",
                "-C", f"DSID={value}",
                VPN_URL
            ])

def main():
    app = QApplication(sys.argv)
    window = VPNLoginWindow()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
