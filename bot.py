import time
import requests
from bs4 import BeautifulSoup

LOGIN_URL = "https://jiangsss.com/login"
DATA_URL = "https://jiangsss.com/index.html"

USERNAME = "15577005208"
PASSWORD = "aA272455"

session = requests.Session()

def login():
    data = {
        "username": USERNAME,
        "password": PASSWORD
    }
    r = session.post(LOGIN_URL, data=data)
    if "退出" in r.text or "logout" in r.text:
        print("登录成功")
    else:
        print("登录失败")

def get_data():
    r = session.get(DATA_URL)
    soup = BeautifulSoup(r.text, "html.parser")
    return soup.get_text()

history = []

def analyze(text):
    global history

    result = None

    if "左" in text:
        result = "左"
    elif "右" in text:
        result = "右"
    elif "单" in text:
        result = "单"
    elif "双" in text:
        result = "双"

    if result:
        history.append(result)

    history = history[-20:]  # 只保留最近20期

    if len(history) >= 3:
        last3 = history[-3:]

        if last3 == ["左","左","左"]:
            return "连左3次，右概率上升"
        if last3 == ["右","右","右"]:
            return "连右3次，左概率上升"
        if last3 == ["单","单","单"]:
            return "连单3次，双概率上升"
        if last3 == ["双","双","双"]:
            return "连双3次，单概率上升"

    return f"当前走势：{history[-1] if history else '未知'}"

def run():
    login()
    while True:
        data = get_data()
        prediction = analyze(data)
        print("预测:", prediction)
        time.sleep(60)

if __name__ == "__main__":
    run()
