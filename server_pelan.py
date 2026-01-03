import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DATA_FILE = 'data_pelan.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except:
        return []

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/api/pelan', methods=['GET'])
def get_data():
    return jsonify(load_data())

@app.route('/api/pelan', methods=['POST'])
def handle_post():
    all_data = load_data()
    req = request.json
    idx = req.get('editIndex')
    new_entry = req.get('data')
    if idx == -1:
        all_data.append(new_entry)
    else:
        all_data[idx] = new_entry
    save_data(all_data)
    return jsonify({"msg": "Berjaya"}), 200

@app.route('/api/pelan/padam', methods=['POST'])
def padam_data():
    all_data = load_data()
    indexs = request.json.get('indexs', [])
    new_data = [d for i, d in enumerate(all_data) if i not in indexs]
    save_data(new_data)
    return jsonify({"msg": "Padam Berjaya"}), 200

@app.route('/api/pelan/import', methods=['POST'])
def import_data():
    try:
        new_data = request.json.get('fullData', [])
        save_data(new_data)
        return jsonify({"msg": "Import Berjaya"}), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)