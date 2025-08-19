from flask import Blueprint
from flask import request
import datetime

route_my = Blueprint('user_page', __name__)
@route_my.route('/feedback', methods=['POST','GET'])
def feedback():
    if request.method == 'POST':
        data = request.get_json(force=True)
        print(data)
        return 'success'
    elif request.method == 'GET':
        date = datetime.datetime.now()
        print(str(date))
        return str(date)
    else:
        return 'error'


@route_my.route('/aboutUs', methods=['GET'])
def about_us():
    file = open('common/models/introduction.txt','r')
    return file
