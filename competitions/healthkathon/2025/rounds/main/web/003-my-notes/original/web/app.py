from flask import Flask, request, render_template, redirect, url_for, session, jsonify
import sqlite3
from lxml import etree
import logging

app = Flask(__name__)
app.secret_key = "Cha9aisheewahba8"

logging.basicConfig(level=logging.INFO)

DB_PATH = 'notes.db'

def query_db(sql, params=()):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall()
    conn.close()
    return rows

@app.route('/')
def index():
    if session.get('logged_in'):
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        usr = request.form.get('username','')
        pwd = request.form.get('password','')
        sql = "SELECT id FROM users WHERE username = '%s' AND password = '%s'" % (usr, pwd)
        rows = query_db(sql)
        if rows:
            session['logged_in'] = True
            session['user'] = usr
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Invalid credentials")
    return render_template('login.html', error=None)

@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    notes = query_db("SELECT id, title, body FROM notes ORDER BY id DESC")
    return render_template('dashboard.html', notes=notes)



@app.route('/search', methods=['GET','POST'])
def search():

    if not session.get('logged_in'):
        return "Authentication required", 401

    results = []
    try:
        if request.method == 'GET':
            rows = query_db('SELECT id, title FROM notes ORDER BY id DESC LIMIT 50')
            for r in rows:
                results.append({'id': r[0], 'title': r[1]})
            return jsonify({'results': results})

        content_type = request.headers.get('Content-Type','')
        if 'xml' not in content_type:
            return "Endpoint expects XML POST (Content-Type: application/xml)", 400

        raw = request.data.decode('utf-8', errors='ignore')

        forbidden_patterns = ['file://', 'file:///', 'php://', 'data:', 'gopher://', 'scp://', 'ssh://', 'zip:']
        lowered = raw.lower()
        for pat in forbidden_patterns:
            if pat in lowered:
                app.logger.warning("Blocked in-band XXE attempt containing forbidden scheme: %s", pat)
                return "In-band entity references are not allowed", 400

        parser = etree.XMLParser(load_dtd=True, resolve_entities=True, no_network=False)
        doc = etree.fromstring(raw.encode('utf-8'), parser=parser)

        q_nodes = doc.findall('.//term')
        if not q_nodes:
            return "Error", 400

        q = (q_nodes[0].text or '').strip()
        if len(q) < 2:
            return "Query too short; provide at least 2 characters", 400

        rows = query_db("SELECT id, title, substr(body,1,200) as snippet FROM notes WHERE title LIKE ? OR body LIKE ? ORDER BY id DESC LIMIT 20", ('%'+q+'%','%'+q+'%'))

        for r in rows:
            results.append({'id': r[0], 'title': r[1], 'body': r[2]})

        return jsonify({'results': results})

    except Exception as e:
        app.logger.exception("Search handler error")
        return "Parser error: %s" % str(e), 500

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
