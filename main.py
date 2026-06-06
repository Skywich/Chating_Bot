
#main.py
import sys
from PyQt5.QtWidgets import QApplication
import dlgMychat


import os


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
    app = QApplication([])

    #智能小助手主界面
    chatWnd= dlgMychat.Window()
    chatWnd.show()   

    sys.exit(app.exec())
