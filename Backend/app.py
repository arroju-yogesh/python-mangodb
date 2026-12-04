import os

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)

load_dotenv()

client = MongoClient(os.getenv('MONGO_URI'))
collection = client.testdb['flask_tutorial']


@app.route('/submit', methods=['POST'])
def submit():
    if not os.getenv('MONGO_URI'):
        return jsonify({"error": "MongoDB is not configured. Set MONGO_URI and try again."}), 500

    form_data = dict(request.form)
    try:
        collection.insert_one(form_data)
    except PyMongoError:
        app.logger.exception("Failed to save submitted form data")
        return jsonify({"error": "Could not save your data. Please try again."}), 500

    return {"message": "Data submitted successfully"}


@app.route('/view')
def view():
    users = list(collection.find())
    for user in users:
        user['_id'] = str(user['_id'])

    return jsonify(users)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9000)
