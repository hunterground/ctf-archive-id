from flask import Flask, render_template, jsonify, request, redirect, url_for, flash, session
import sqlite3

app = Flask(__name__)
app.secret_key = '0xshdax_w4s_here!'

def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    if 'user_id' not in session:
        return redirect('/login', code=302)
    else:
        return redirect('/dashboard', code=302)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()

        if user is None:
            flash('Username does not exist.')
        elif password != user['password']:
            flash('Incorrect password.')
        else:
            session['user_id'] = user['id']
            conn = get_db_connection()
            roles = conn.execute('SELECT roles.name FROM roles '
                                 'JOIN user_roles ON roles.id = user_roles.role_id '
                                 'WHERE user_roles.user_id = ?', (user['id'],)).fetchall()
            conn.close()
            session['roles'] = [role['name'] for role in roles]
            flash('Login successful!')
            return redirect(url_for('dashboard'))

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please login first.')
        return redirect(url_for('login'))


    user_roles = session.get('roles', [])
    return render_template('dashboard.html', roles=user_roles)

@app.route('/list_of_bakso')
def list_bakso():
    if 'user_id' not in session:
        flash('Please login first.')
        return redirect(url_for('login'))

    user_roles = session.get('roles', [])
    return render_template('list_bakso.html', roles=user_roles)

@app.route('/activity_users')
def activity_users():
    if 'user_id' not in session:
        flash('Please login first.')
        return redirect(url_for('login'))
    
    user_roles = session.get('roles', [])
    if 'admin' not in user_roles:
        flash('Access denied. You do not have permission to view this page.')
        return redirect(url_for('dashboard'))

    return render_template('activity.html', roles=user_roles)

@app.route('/users_management')
def users_management():
    if 'user_id' not in session:
        flash('Please login first.')
        return redirect(url_for('login'))
    
    user_roles = session.get('roles', [])
    if 'admin' not in user_roles:
        flash('Access denied. You do not have permission to view this page.')
        return redirect(url_for('dashboard'))

    return render_template('users_management.html', roles=user_roles)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.')
    return redirect(url_for('login'))

## API

@app.route('/api/list_of_bakso', methods=['GET'])
def api_list_of_bakso():
    if 'user_id' in session:
        return jsonify({"data":[{"id":"1","nama":"Bakso Urat","price":15000},{"id":"2","nama":"Bakso Yamie","price":13000},{"id":"3","nama":"Bakso Polos Super","price":16000},{"id":"4","nama":"Bakso Mercon","price":20000},{"id":"5","nama":"Bakso Ikan","price":14500},{"id":"6","nama":"Bakso Beranak","price":22000},{"id":"7","nama":"Bakso Emak","price":18000},{"id":"8","nama":"Bakso Janda","price":15000},{"id":"9","nama":"Bakso Telur","price":17000},{"id":"10","nama":"Bakso Sapi","price":14000},{"id":"11","nama":"Bakso Ayam","price":12000},{"id":"12","nama":"Bakso Tahu","price":11000},{"id":"13","nama":"Bakso Keju","price":19000},{"id":"14","nama":"Bakso Udang","price":16000},{"id":"15","nama":"Bakso Cumi","price":18000},{"id":"16","nama":"Bakso Jamur","price":13000},{"id":"17","nama":"Bakso Lobster","price":25000},{"id":"18","nama":"Bakso Singkong","price":10000},{"id":"19","nama":"Bakso Sayur","price":12000},{"id":"20","nama":"Bakso Jagung","price":11500},{"id":"21","nama":"Bakso Mie","price":13500},{"id":"22","nama":"Bakso Tofu","price":14000},{"id":"23","nama":"Bakso Pangsit","price":12500},{"id":"24","nama":"Bakso Kentang","price":10500},{"id":"25","nama":"Bakso Bakar","price":20000}]}), 200
    else:
        return jsonify({'message': 'Unauthorized access. Please log in.'}), 401

@app.route('/api/users', methods=['GET'])
def api_users_management():
    if 'user_id' not in session:
        return jsonify({'message': 'Unauthorized access. Please log in.'}), 401

    user_roles = session.get('roles', [])
    if 'admin' not in user_roles:
        return jsonify({'message': 'Access denied. You do not have permission to view this.'}), 403
    
    return jsonify({"data": [{"id": "1", "user": "kautsar"}, {"id": "2", "user": "alice"}, {"id": "3", "user": "bob"}, {"id": "4", "user": "akang_bakso"} ]}), 200

@app.route('/api/activity_users', methods=['GET'])
def api_activity_users():
    if 'user_id' not in session:
        return jsonify({'message': 'Unauthorized access. Please log in.'}), 401
    
    user_roles = session.get('roles', [])
    if 'admin' not in user_roles:
        return jsonify({'message': 'Access denied. You do not have permission to view this.'}), 403

    return jsonify({"data": [{"id": 1, "user": "bob", "user-agent": "Mozilla/5.0 (Linux; Android 12; moto g pure) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36"}, {"id": 2, "user": "alice", "user-agent": "Mozilla/5.0 (Linux; Android 13; SM-A515U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36"}, {"id": 3, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 4, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36"}, {"id": 5, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 6, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36"}, {"id": 7, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"}, {"id": 8, "user": "kautsar", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 9, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 10, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 11, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0"}, {"id": 12, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36"}, {"id": 13, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"}, {"id": 14, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 15, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 16, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 17, "user": "kautsar", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 18, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 19, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 20, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0"}, {"id": 21, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36"}, {"id": 22, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"}, {"id": 23, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 25, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 26, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 27, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 28, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 29, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 30, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 31, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 32, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 33, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 34, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 35, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 36, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 37, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}, {"id": 38, "user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}, {"id": 39, "user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 11_6_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.3 Safari/605.1.15"}, {"id": 40, "user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 11; SM-A715F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Mobile Safari/537.36"}]}), 200

@app.route('/api/activity_users/<uuid:activity_id>', methods=['GET'])
def api_activity_users_by_id(activity_id):
    activity_id_str = str(activity_id)
    if 'user_id' not in session:
        return jsonify({'message': 'Unauthorized access. Please log in.'}), 401

    activity_data = {
        "aabb9fe1-a319-4072-8cea-9d69ba78bc66": {"user": "bob", "user-agent": "Mozilla/5.0 (Linux; Android 12; moto g pure) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36"},
        "15532e43-4683-4781-bc4f-60d4e1542db8": {"user": "alice", "user-agent": "Mozilla/5.0 (Linux; Android 13; SM-A515U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36"},
        "1fc2f82e-827e-4eee-86a8-374b1780430c": {"user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"},
        "9b7bb6f4-8002-4e29-8820-a8ca8af6a752": {"user": "akang_bakso", "user-agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36"},
        "6070c8ef-4b18-47df-bd38-b43420d09704": {"user": "bob", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"},
        "bc438aa6-31eb-4f75-9ddd-6a8235c6536a": {"user": "alice", "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36"},
        "b3d769ee-91c9-49f3-91c5-ff408da18d16": {"user": "akang_bakso", "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"},
        "650dfde6-17e3-47d4-960b-4e9a4a49a06c": {"user": "kautsar", "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}
    }
    if activity_id_str in activity_data:
        return jsonify(activity_data[activity_id_str])
    else:
        return jsonify({"error": "Activity ID not found"}), 404

@app.route('/api/flag', methods=['GET'])
def api_flag():
    if 'user_id' not in session:
        return jsonify({'message': 'Unauthorized access. Please log in.'}), 401
        
    user_roles = session.get('roles', [])
    if 'admin' not in user_roles:
        return jsonify({'message': 'Access denied. You do not have permission to view this.'}), 403
    
    return jsonify({"data": [{"flag": "0byteCTF{ay4h_aku_ing!n_m3nj4di_Bug_hUntingGgGg_ce2af14b33}"}]}), 200


if __name__ == '__main__':
    app.run(debug=False)
