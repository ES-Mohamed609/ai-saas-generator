from datetime import datetime
from app import db


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(db.String(120), unique=True)

    password_hash = db.Column(db.String(128))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    posts = db.relationship("Post", backref="author")


class Post(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    content = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))


class AIRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    prompt = db.Column(db.Text, nullable=False)

    response = db.Column(db.Text)

    model = db.Column(db.String(100))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
