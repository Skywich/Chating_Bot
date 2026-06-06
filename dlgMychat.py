
from PyQt5.QtWidgets import *
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QWidget, QMessageBox
from UIMychat_ui import Ui_DlgMychat
from openai import OpenAI
import pandas as pd
import datetime
import os

# ==================== 1. 配置云端大模型参数 ====================
API_KEY = "sk-sddypftxjutormxibjiljkqguabdnxfuazegipwuvqymaxpx" 
BASE_URL = "https://api.siliconflow.cn/v1"
MODEL_NAME = "deepseek-ai/DeepSeek-V3"

excelName = os.path.join("聊天记录", "对话记录.xlsx")


# ==================== 2. 后台网络请求线程（解决死机） ====================
class FetchReplyThread(QThread):
    """专门在后台负责向AI服务器发送请求的线程，防止主界面卡死"""
    finished_signal = pyqtSignal(str)  # 成功时传回AI的回复
    error_signal = pyqtSignal(str)     # 失败时传回错误信息

    def __init__(self, client, messages):
        super().__init__()
        self.client = client
        self.messages = messages

    def run(self):
        try:
            # 调用云端 API
            response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=self.messages,
                stream=False
            )
            reply = response.choices[0].message.content
            self.finished_signal.emit(reply)
        except Exception as e:
            self.error_signal.emit(str(e))


# ==================== 3. 主窗口逻辑 ====================
class Window(QWidget, Ui_DlgMychat):
    def __init__(self):
        super(Window, self).__init__()
        self.setupUi(self)

        # 初始化云端客户端，取代了以前沉重的 LoadModel()
        self.client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

        self.messages = []  # 存放聊天上下文

        # 绑定两个按钮的点击事件
        self.btnSend.clicked.connect(self.send_follow_up)  # 追问模式
        self.btnReset.clicked.connect(self.send_new_topic) # 新建话题

    def send_follow_up(self):
        """发送（追问模式）：保留之前的聊天记忆"""
        self.process_send(is_new_topic=False)

    def send_new_topic(self):
        """发送（新建话题）：清空记忆，重新开始"""
        self.messages = []  # 清空历史上下文
        self.process_send(is_new_topic=True)

    def process_send(self, is_new_topic):
        # 1. 获取用户输入
        text = self.txtInput.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "提示", "不能发送空消息！")
            return

        # 2. 清空输入框
        self.txtInput.clear()

        # 3. 如果是新话题，在界面上加个分割线提示
        if is_new_topic:
            self.txtOutput.append("\n" + "="*20 + " 开启新话题 " + "="*20 + "\n")

        # 4. 在界面上显示用户的发言
        self.txtOutput.append(f"【我】: {text}\n")

        # 5. 将新对话加入历史记录
        self.messages.append({"role": "user", "content": text})

        # 6. 禁用按钮，显示思考状态，防止用户连续狂点
        self.btnSend.setEnabled(False)
        self.btnReset.setEnabled(False)
        self.txtOutput.append("【小智】: 正在思考中...")

        # 7. 启动后台线程请求 API
        self.thread = FetchReplyThread(self.client, self.messages)
        self.thread.finished_signal.connect(self.on_fetch_success)
        self.thread.error_signal.connect(self.on_fetch_error)
        self.thread.start()

    def on_fetch_success(self, reply):
        """后台成功拿到AI回复后的处理"""
        # 恢复按钮状态
        self.btnSend.setEnabled(True)
        self.btnReset.setEnabled(True)

        # 移除“正在思考中...”字样（简单粗暴的方法是直接追加新内容）
        self.txtOutput.append(f"【小智】: {reply}\n")

        # 将AI的发言加入历史记录
        self.messages.append({"role": "assistant", "content": reply})

        # 调用保存Excel的函数
        self.save_to_excel()

    def on_fetch_error(self, err_msg):
        """网络请求失败时的处理"""
        self.btnSend.setEnabled(True)
        self.btnReset.setEnabled(True)
        self.txtOutput.append(f"\n【系统错误】: 无法连接到云端AI，原因: {err_msg}\n")

    def save_to_excel(self):
        """保存聊天记录到Excel"""
        try:
            os.makedirs("聊天记录", exist_ok=True)
            columns = ['时间', '用户名', '机器人名', '用户对话', '机器人对话', '是否追问', '模型名称']
            
            # 准备数据
            msg1 = self.messages[-2]
            msg2 = self.messages[-1]
            now = datetime.datetime.now()
            时间 = now.strftime('%Y-%m-%d %H:%M:%S')
            用户名 = msg1["role"]
            机器人名 = msg2["role"]
            用户对话 = msg1["content"]
            机器人对话 = msg2["content"]
            是否追问 = "是" if len(self.messages) > 2 else "否"
            模型名称 = MODEL_NAME
            
            data = [时间, 用户名, 机器人名, 用户对话, 机器人对话, 是否追问, 模型名称]

            # 核心逻辑：读取或创建
            if os.path.exists(excelName):
                df = pd.read_excel(excelName)
                # 检查列名是否匹配，不匹配则重置（防止旧文件格式冲突）
                if list(df.columns) != columns:
                    df = pd.DataFrame(columns=columns)
            else:
                df = pd.DataFrame(columns=columns)

            # 使用 loc 追加数据
            df.loc[len(df)] = data
            df.to_excel(excelName, index=False, sheet_name='Sheet1')
            
        except Exception as e:
            print(f"保存Excel失败: {e}")