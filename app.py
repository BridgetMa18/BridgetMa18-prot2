from flask import Flask, render_template, request, g, redirect, url_for
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent
DB_PATH = ROOT / 'templates.db'

app = Flask(__name__)

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(str(DB_PATH))
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(_exc):
    db = g.pop('db', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    q = request.args.get('q', '').strip()
    course = request.args.get('course', '').strip()
    professor = request.args.get('professor', '').strip()

    db = get_db()
    clauses = []
    params = []
    if q:
        clauses.append('(title LIKE ? OR description LIKE ? OR tags LIKE ? OR professor LIKE ? OR courseCode LIKE ?)')
        like = f'%{q}%'
        params += [like, like, like, like, like]
    if course:
        clauses.append('courseCode = ?')
        params.append(course)
    if professor:
        clauses.append('professor = ?')
        params.append(professor)

    where = ('WHERE ' + ' AND '.join(clauses)) if clauses else ''
    items = db.execute(f'SELECT * FROM templates {where} ORDER BY lastUpdated DESC', params).fetchall()

    courses = [r['courseCode'] for r in db.execute('SELECT DISTINCT courseCode FROM templates ORDER BY courseCode').fetchall()]
    professors = [r['professor'] for r in db.execute('SELECT DISTINCT professor FROM templates ORDER BY professor').fetchall()]

    return render_template('index.html', items=items, courses=courses, professors=professors, q=q, course=course, professor=professor)

@app.route('/template/<int:tid>')
def template_detail(tid: int):
    db = get_db()
    t = db.execute('SELECT * FROM templates WHERE id = ?', (tid,)).fetchone()
    if not t:
        return redirect(url_for('index'))
    return render_template('detail.html', t=t)

if __name__ == '__main__':
    if not DB_PATH.exists():
        print('Database not found. Run `python seed_db.py` first.')
    app.run(debug=True, port=5002)

