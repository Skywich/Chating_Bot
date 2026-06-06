
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_DlgMychat(object):
    def setupUi(self, DlgMychat):
        DlgMychat.setObjectName("DlgMychat")
        DlgMychat.resize(1266, 886)
        self.btnSend = QtWidgets.QPushButton(DlgMychat)
        self.btnSend.setGeometry(QtCore.QRect(20, 810, 281, 41))
        self.btnSend.setObjectName("btnSend")
        self.btnReset = QtWidgets.QPushButton(DlgMychat)
        self.btnReset.setGeometry(QtCore.QRect(330, 810, 291, 41))
        self.btnReset.setObjectName("btnReset")
        self.groupBox = QtWidgets.QGroupBox(DlgMychat)
        self.groupBox.setGeometry(QtCore.QRect(20, 550, 1171, 261))
        self.groupBox.setObjectName("groupBox")
        self.txtInput = QtWidgets.QTextEdit(self.groupBox)
        self.txtInput.setGeometry(QtCore.QRect(10, 40, 1151, 201))
        self.txtInput.setObjectName("txtInput")
        self.label = QtWidgets.QLabel(self.groupBox)
        self.label.setGeometry(QtCore.QRect(230, 0, 54, 12))
        self.label.setObjectName("label")
        self.groupBox_2 = QtWidgets.QGroupBox(DlgMychat)
        self.groupBox_2.setGeometry(QtCore.QRect(30, 20, 1161, 501))
        self.groupBox_2.setObjectName("groupBox_2")
        self.txtOutput = QtWidgets.QTextEdit(self.groupBox_2)
        self.txtOutput.setGeometry(QtCore.QRect(10, 40, 1141, 451))
        self.txtOutput.setObjectName("txtOutput")
        self.pushButton = QtWidgets.QPushButton(DlgMychat)
        self.pushButton.setGeometry(QtCore.QRect(130, 540, 75, 23))
        self.pushButton.setObjectName("pushButton")
        self.textEdit = QtWidgets.QTextEdit(DlgMychat)
        self.textEdit.setGeometry(QtCore.QRect(370, 520, 104, 64))
        self.textEdit.setObjectName("textEdit")

        self.retranslateUi(DlgMychat)
        QtCore.QMetaObject.connectSlotsByName(DlgMychat)

    def retranslateUi(self, DlgMychat):
        _translate = QtCore.QCoreApplication.translate
        DlgMychat.setWindowTitle(_translate("DlgMychat", "Dialog"))
        self.btnSend.setText(_translate("DlgMychat", "发送（追问模式）"))
        self.btnReset.setText(_translate("DlgMychat", "发送（新建话题）"))
        self.groupBox.setTitle(_translate("DlgMychat", "我"))
        self.label.setText(_translate("DlgMychat", "TextLabel"))
        self.groupBox_2.setTitle(_translate("DlgMychat", "小智"))
        self.pushButton.setText(_translate("DlgMychat", "PushButton"))
