# app.py - simple Flask app demonstrating sample sensitive info storage (DEMO ONLY)
# WARNING: Do NOT store real secrets like this in production. This is for assignment/demo only.
# Requirements: pip install flask
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# Sample 'sensitive' configuration (fake/sample values only)
SAMPLE_SECRETS = {
    "db_user": "sample_user",
    "db_password": "SampleP@ssw0rd123",   # sample only
    "api_key": "AKIAIOSFODNN7EXAMPLE",
    "ip_address": "192.0.2.10"
}

INDEX_HTML = """<!doctype html>
<title>Flask Demo</title>
<h2>Flask Demo App (Sample Sensitive Info)</h2>
<ul>
  <li>DB User: {{ secrets.db_user }}</li>
  <li>DB Password: {{ secrets.db_password }}</li>
  <li>API Key: {{ secrets.api_key }}</li>
  <li>IP Address: {{ secrets.ip_address }}</li>
</ul>
<p>This app is for learning/demo only. Do NOT use real credentials in code.</p>
"""

@app.route('/')
def index():
    return render_template_string(INDEX_HTML, secrets=SAMPLE_SECRETS)

if __name__ == '__main__':
    app.run(debug=True)
