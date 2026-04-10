from flask import Flask
from controllers.todo_controller import todo_controller
from models import db
from config import Config
from middleware.authentication_middleware import require_login_middleware
from middleware.request_timing_logger import request_timing_logger
from middleware.error_handler import setup_error_handler
from controllers.user_controller import user_controller
from controllers.theme_controller import theme_controller

app = Flask(__name__)

app.config.from_object(Config)  

app.secret_key = app.config.get('SECRET_KEY', 'secure_key')
# Initialize the database
db.init_app(app)

# Create tables if they don't exist
with app.app_context():
    db.create_all()

request_timing_logger(app)

setup_error_handler(app)

require_login_middleware(app)

app.register_blueprint(todo_controller)
app.register_blueprint(user_controller)
app.register_blueprint(theme_controller)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)