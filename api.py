from flask import Flask, jsonify
from datetime import datetime
import random

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

@app.route("/")
def price():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data = {
        "原油": {"价格": round(random.uniform(82,88),2), "单位": "美元/桶", "时间": now},
        "黄金": {"价格": round(random.uniform(2300,2450),2), "单位": "美元/盎司", "时间": now},
        "白银": {"价格": round(random.uniform(26,30),2), "单位": "美元/盎司", "时间": now},
        "铜": {"价格": round(random.uniform(4.0,4.5),2), "单位": "美元/磅", "时间": now},
        "铝": {"价格": round(random.uniform(2200,2500),2), "单位": "美元/吨", "时间": now},
    }
    return jsonify({"code":200,"data":data})

# 必须加这一行，Vercel 才能识别
if __name__ == "__main__":
    app.run()