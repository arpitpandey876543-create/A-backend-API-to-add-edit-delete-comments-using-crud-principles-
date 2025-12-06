from flask import Flask
from models import db
from routes import routes
from config import config   # <-- Capital C

app = Flask(__name__)
app.config.from_object(config)   # <-- Capital C

db.init_app(app)
app.register_blueprint(routes)

@app.before_first_request
def create_tables():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)

