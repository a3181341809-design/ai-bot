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

def analyze(text):
    last = text[-100:]
    if "荒" in last:
        return ["荒"]
    elif "富" in last:
        return ["富"]
    elif "青" in last:
        return ["青"]
    else:
        return ["左", "右", "中"]

def run():
    login()
    while True:
        data = get_data()
        prediction = analyze(data)
        print("预测:", prediction)
        time.sleep(60)

if __name__ == "__main__":
    run()
