from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_script import Manager
import os
from flask_cors import CORS


class Application(Flask):
    def __init__(self,import_name,template_folder=None):
        super(Application, self).__init__(import_name,template_folder=template_folder)
        self.config.from_pyfile('config/local_setting.py')
        db.init_app(self)


db = SQLAlchemy()
app = Application(__name__,template_folder=os.getcwd()+"/web/templates/")
CORS(app, resources=r'/*')
manager = Manager(app)


