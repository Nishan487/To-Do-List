from app import create_app,db
from app.create_db import Task
app = create_app()
with app.app_context():
    db.create_all()
    db.session.commit()
if __name__ == "__main__":
    app.run(debug=True)
