from flask import Flask, request
from flask_cors import CORS
from app.routes.base import base_bp
from app.routes.banking import banking_bp
from app.routes.leaderboard import leaderboard_bp
from app.routes.offset import offset_bp

def create_app():
    app = Flask(__name__)
    
    # Debug: Print all incoming requests
    @app.before_request
    def before_request():
        print("\n=== Incoming Request ===")
        print(f"Method: {request.method}")
        print(f"URL: {request.url}")
        print(f"Headers: {dict(request.headers)}")
    
    # Debug: Print all outgoing responses
    @app.after_request
    def after_request(response):
        print("\n=== Outgoing Response ===")
        print(f"Status: {response.status}")
        print(f"Headers: {dict(response.headers)}")
        return response
    
    # Simpler CORS configuration
    CORS(app, 
        origins="http://localhost:5173",  # Single origin as string
        allow_credentials=True,
        methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        supports_credentials=True
    )
    
    # Register blueprints
    app.register_blueprint(base_bp)
    app.register_blueprint(banking_bp)
    app.register_blueprint(leaderboard_bp)
    app.register_blueprint(offset_bp)
    
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)