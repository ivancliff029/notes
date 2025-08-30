from flask import Flask, jsonify, request
from flask_cors import CORS
import db

app = Flask(__name__)
CORS(app)

db.init_db()

@app.route("/notes", methods=["GET"])
def get_notes():
    notes = db.get_notes()
    return jsonify(notes)
    data = request.json
    #get the text property from the data response object
    text = data.get("text")
    if not text:
        return jsonify({"error": "Text is required"}), 400
    db.insert_note(text)

    #fetch the latest insertd note(so frontend gets an ID too)
    notes = db.get_notes()
    new_note = notes[-1] #last inserted
    return jsonify({"message":"Note Added"}), 201

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    text = data.get("text")
    if not text:
        return jsonify({"error": "Text is required"}), 400
    
    new_note = db.insert_note(text)   # returns {"id": x, "text": y}
    return jsonify(new_note), 201


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    db.delete_note(note_id)
    return jsonify({"id": note_id}), 200

@app.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    data = request.json
    new_text = data.get("text")

    if not new_text:
        return jsonify({"error":"Text is required"}), 400
    db.update_note(note_id, new_text)
    updated_note = {"id": note_id, "text": new_text}
    return jsonify(updated_note), 200

if __name__ == "__main__":
    app.run(debug=True) 