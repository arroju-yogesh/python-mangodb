import os
from datetime import datetime

import requests
from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)

BACKEND_URL = os.getenv('BACKEND_URL', 'http://localhost:9000')


def render_home(error=None, status=200):
    day_of_week = datetime.today().strftime('%A')
    current_time = datetime.today().strftime('%H:%M:%S')
    return render_template(
        'index.html',
        day_of_week=day_of_week,
        current_time=current_time,
        error=error,
    ), status


@app.route('/submit', methods=['POST'])
def submit_form():
    form_data = dict(request.form)
    try:
        response = requests.post(
            f'{BACKEND_URL}/submit',
            data=form_data,
            timeout=10,
        )
    except requests.RequestException:
        app.logger.exception("Failed to submit form to the backend")
        return render_home(
            "Unable to submit your data. Please check the server connection and try again.",
            502,
        )

    if not response.ok:
        try:
            backend_result = response.json()
        except ValueError:
            backend_result = {}
        error = (
            backend_result.get('error')
            if isinstance(backend_result, dict)
            else None
        )
        return render_home(
            error or f"Submission failed (server returned HTTP {response.status_code}).",
            502,
        )

    return redirect(url_for('success'))


@app.route('/view')
def view():
    response = requests.get(f'{BACKEND_URL}/view')
    users = response.json()
    return jsonify(users)


@app.route('/success')
def success():
    return render_template('success.html')


@app.route('/')
def home():
    return render_home()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
