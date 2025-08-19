from app import db
import datetime

class feedback(db.Model):
    __tablename__ = 'feedback'
    userID = db.Column(db.String(50), primary_key=True)
    content = db.Column(db.Text,unique=True,nullable=False)
    date = db.Column(db.DateTime,default=datetime.datetime.now())

def __init__(self, userID, content):
        self.userID = userID
        self.content = content
        self.date = datetime.datetime.now()


