import requests
from flask import Blueprint
from flask import request
from flask import jsonify

APPID = str('wx74204943582f7aaa')
SECRET= str('6946e10b215d1a85908a5a5adf092f6c')
route_index = Blueprint('index_page', __name__)
@route_index.route('/',methods=['POST','GET'])
def index():
    if request.method == 'POST':
        code = request.get_json(force=True)
        CODE = code['code']
        print(CODE)
        url = 'https://api.weixin.qq.com/sns/jscode2session?appid='+APPID+'&secret='+SECRET+'&js_code='+CODE+'&grant_type=authorization_code'
        print(url)
        response = requests.get(url)
        data = response.json()
        if 'openid' in data:
            print(data['openid'],data['session_key'])
            return jsonify({"openid": data['openid'], "session_key": data['session_key']})
        else:
            return jsonify({"error": data.get('errmsg', 'Unknown error')}), data.get('errcode', 500)
    else: return 'success'