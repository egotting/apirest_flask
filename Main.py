from flask import Flask

from src.controller.UserController import UserController

app = Flask(__name__)
UserController.register(app)

if __name__ == "__main__":
    app.run(debug=True, port=8080, host='0.0.0.0')
