from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "message": "Nicchen JWT API is running",
        "usage": "/access-jwt?access_token={your_token}"
    })

@app.route('/access-jwt', methods=['GET'])
def access_jwt():
    # Attempt to get 'access_token' or 'token'
    access_token = request.args.get('access_token') or request.args.get('token')
    
    if not access_token:
        return jsonify({
            "success": False,
            "error": "Missing access_token parameter"
        }), 400

    url = "https://danger-wishlist-manager.vercel.app/api/process-token"
    payload = {
        "token": access_token,
        "token_type": "eat_token"
    }

    try:
        response = requests.post(url, json=payload, timeout=15)
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                # Return the decoded data, focusing on the jwt_token
                return jsonify({
                    "success": True,
                    "nickname": data.get("nickname"),
                    "account_id": data.get("account_id"),
                    "region": data.get("region"),
                    "jwt": data.get("jwt_token"),
                    "by": "!Nicchen"
                })
            else:
                return jsonify({
                    "success": False,
                    "error": "Invalid or expired token"
                }), 401
        else:
            return jsonify({
                "success": False,
                "error": f"Upstream API error: {response.status_code}"
            }), response.status_code
    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"Internal Server Error: {str(e)}"
        }), 500

# For Vercel, the app instance must be named 'app'
if __name__ == "__main__":
    app.run(debug=True)
