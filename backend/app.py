import os
import time
from flask import Flask, jsonify, Response

app = Flask(__name__)
STARTED_AT = time.time()
REQUEST_COUNT = 0

@app.before_request
def count_request():
    global REQUEST_COUNT
    REQUEST_COUNT += 1

@app.get('/health')
def health():
    return jsonify({
        'status': 'ok',
        'service': 'production-cicd-api',
        'environment': os.getenv('APP_ENV', 'local'),
        'uptime_seconds': round(time.time() - STARTED_AT, 2)
    })

@app.get('/api/releases')
def releases():
    return jsonify({
        'release': '2026.06.1',
        'branch_protection': True,
        'checks': ['unit-tests', 'docker-build', 'compose-config', 'security-review'],
        'owner': 'Soyoye Olayinka'
    })

@app.get('/metrics')
def metrics():
    body = f'''# HELP app_requests_total Total HTTP requests handled by the API
# TYPE app_requests_total counter
app_requests_total {REQUEST_COUNT}
# HELP app_uptime_seconds API uptime in seconds
# TYPE app_uptime_seconds gauge
app_uptime_seconds {round(time.time() - STARTED_AT, 2)}
'''
    return Response(body, mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('API_PORT', '5000')))
