from web.controllers.index import route_index
from web.controllers.my.my import route_my
from app import app


app.register_blueprint(route_my,url_prefix='/my')
app.register_blueprint(route_index,url_prefix='/')