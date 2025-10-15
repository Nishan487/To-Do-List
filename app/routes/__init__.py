# D:\Desktop\Py folder structure\app\routes\__init__.py

  # Assuming the file is named auth.py
# If the file is named something else, change 'auth' accordinglyfrom flask import Flask 
# from flask_sqlalchemy import SQLAlchemy
# from flask import Flask
# db = SQLAlchemy()
# def create_app():
#     app = Flask(__name__)
#     app.config['SECRET_KEY']="MY_SECRET_KEY"
#     app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///site.db'
#     app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
    
#     # app.__init__(app)
#     db.init_app(app)
#     from .auth import auth_bp
#     from .tasks import tasks_bp
#     app.register_blueprint(auth_bp)
#     app.register_blueprint(tasks_bp)
    
#     return app