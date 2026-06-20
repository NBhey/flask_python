from flask import Flask, request, jsonify
from flask_cors import CORS
from users import users_bp

def create_app():
    app = Flask(__name__)
    app.json.ensure_ascii = False
    app.register_blueprint(users_bp)

    CORS(app)

    @app.route("/")
    def index():
        return "<h1>Привет, Flask!</h1>"

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": f"Not found {e}"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": f"Internal server error"}), 500

    @app.route("/ping")
    def ping():
        return "<h1>pong</h1>"

    @app.route('/echo', methods=['POST'])
    def echo():
        data = request.get_json()
        name = data.get("name", "аноним")
        return jsonify({"greeting": f"Привет, {name}!", "length":len(name)})

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)