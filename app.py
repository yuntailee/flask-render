# 先引用 flask 套件
from flask import Flask 

# 建立一個 Flask 物件，存成 app
app = Flask(__name__)

# 建立一個路由
@app.route('/') # 這個是路由，表示當有人訪問 / 這個路徑時，就執行 index 函數
def index(): # 這個是函數，表示當有人訪問 / 這個路徑時，就執行這個函數
    return 'Hello, World!' # 這個是回傳值，表示當有人訪問 / 這個路徑時，就回傳 'Hello, World!'

@app.route("/test")
def test():
    return "This is a test page"

# 執行 app
if __name__ == '__main__': # 這個檔案是被 python tired.py 直接執行，才會進到這裡
    app.run(debug=True) # 啟動網站；debug=True 會在程式改動後自動重載