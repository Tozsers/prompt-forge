import sqlite3
import json
import os
from pathlib import Path
from datetime import datetime
from flask import Flask, jsonify, request, render_template, g

app = Flask(__name__)
DB_PATH = Path(__file__).parent / "prompts.db"

# --- Database ---

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop('db', None)
    if db:
        db.close()

def init_db():
    db = sqlite3.connect(DB_PATH)
    db.execute("""
        CREATE TABLE IF NOT EXISTS prompts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL DEFAULT '',
            text TEXT NOT NULL DEFAULT '',
            category TEXT NOT NULL DEFAULT 'General',
            tags TEXT NOT NULL DEFAULT '[]',
            image_url TEXT DEFAULT '',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)
    db.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL DEFAULT ''
        )
    """)
    # Default settings
    db.execute("INSERT OR IGNORE INTO settings VALUES ('global_prefix', '')")
    db.execute("INSERT OR IGNORE INTO settings VALUES ('global_suffix', '')")
    db.commit()
    db.close()

# --- Routes ---

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/prompts")
def api_prompts():
    db = get_db()
    q = request.args.get("q", "").lower()
    category = request.args.get("category", "")
    tag = request.args.get("tag", "")

    sql = "SELECT * FROM prompts WHERE 1=1"
    params = []
    if q:
        sql += " AND (lower(title) LIKE ? OR lower(text) LIKE ?)"
        params += [f"%{q}%", f"%{q}%"]
    if category:
        sql += " AND category = ?"
        params.append(category)
    if tag:
        sql += " AND tags LIKE ?"
        params.append(f'%"{tag}"%')

    sql += " ORDER BY created_at DESC"
    rows = db.execute(sql, params).fetchall()
    result = []
    for r in rows:
        d = dict(r)
        d['tags'] = json.loads(d['tags'])
        result.append(d)
    return jsonify(result)

@app.route("/api/prompts/<int:pid>")
def api_prompt_get(pid):
    db = get_db()
    row = db.execute("SELECT * FROM prompts WHERE id=?", (pid,)).fetchone()
    if not row:
        return jsonify({"error": "Not found"}), 404
    d = dict(row)
    d['tags'] = json.loads(d['tags'])
    return jsonify(d)

@app.route("/api/prompts", methods=["POST"])
def api_prompt_create():
    data = request.json
    now = datetime.now().isoformat()
    db = get_db()
    tags = json.dumps(data.get("tags", []))
    cur = db.execute(
        "INSERT INTO prompts (title,text,category,tags,image_url,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
        (data.get("title",""), data.get("text",""), data.get("category","General"),
         tags, data.get("image_url",""), now, now)
    )
    db.commit()
    return jsonify({"id": cur.lastrowid, "ok": True})

@app.route("/api/prompts/<int:pid>", methods=["PUT"])
def api_prompt_update(pid):
    data = request.json
    now = datetime.now().isoformat()
    db = get_db()
    tags = json.dumps(data.get("tags", []))
    db.execute(
        "UPDATE prompts SET title=?,text=?,category=?,tags=?,image_url=?,updated_at=? WHERE id=?",
        (data.get("title",""), data.get("text",""), data.get("category","General"),
         tags, data.get("image_url",""), now, pid)
    )
    db.commit()
    return jsonify({"ok": True})

@app.route("/api/prompts/<int:pid>", methods=["DELETE"])
def api_prompt_delete(pid):
    db = get_db()
    db.execute("DELETE FROM prompts WHERE id=?", (pid,))
    db.commit()
    return jsonify({"ok": True})

@app.route("/api/categories")
def api_categories():
    db = get_db()
    rows = db.execute("SELECT DISTINCT category, COUNT(*) as cnt FROM prompts GROUP BY category ORDER BY category").fetchall()
    return jsonify([dict(r) for r in rows])

@app.route("/api/tags")
def api_tags():
    db = get_db()
    rows = db.execute("SELECT tags FROM prompts").fetchall()
    all_tags = {}
    for r in rows:
        for t in json.loads(r['tags']):
            all_tags[t] = all_tags.get(t, 0) + 1
    return jsonify([{"tag": k, "count": v} for k, v in sorted(all_tags.items())])

@app.route("/api/settings")
def api_settings_get():
    db = get_db()
    rows = db.execute("SELECT key, value FROM settings").fetchall()
    return jsonify({r['key']: r['value'] for r in rows})

@app.route("/api/settings", methods=["POST"])
def api_settings_save():
    data = request.json
    db = get_db()
    for k, v in data.items():
        db.execute("INSERT OR REPLACE INTO settings VALUES (?,?)", (k, v))
    db.commit()
    return jsonify({"ok": True})

@app.route("/api/import", methods=["POST"])
def api_import():
    data = request.json
    lines = data.get("text", "").splitlines()
    category = data.get("category", "Imported")
    now = datetime.now().isoformat()
    db = get_db()
    count = 0
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Use first 60 chars as title
        title = line[:60] + ("..." if len(line) > 60 else "")
        db.execute(
            "INSERT INTO prompts (title,text,category,tags,image_url,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
            (title, line, category, "[]", "", now, now)
        )
        count += 1
    db.commit()
    return jsonify({"ok": True, "count": count})

@app.route("/api/export")
def api_export():
    db = get_db()
    q = request.args.get("q", "").lower()
    category = request.args.get("category", "")
    tag = request.args.get("tag", "")
    prefix = request.args.get("prefix", "")
    suffix = request.args.get("suffix", "")

    sql = "SELECT * FROM prompts WHERE 1=1"
    params = []
    if q:
        sql += " AND (lower(title) LIKE ? OR lower(text) LIKE ?)"
        params += [f"%{q}%", f"%{q}%"]
    if category:
        sql += " AND category = ?"
        params.append(category)
    if tag:
        sql += " AND tags LIKE ?"
        params.append(f'%"{tag}"%')
    sql += " ORDER BY created_at DESC"

    rows = db.execute(sql, params).fetchall()
    lines = []
    for r in rows:
        text = r['text']
        if prefix:
            text = prefix + ", " + text
        if suffix:
            text = text + ", " + suffix
        lines.append(text)

    return jsonify({"text": "\n".join(lines), "count": len(lines)})

@app.route("/api/demo", methods=["POST"])
def api_demo():
    db = get_db()
    now = datetime.now().isoformat()
    demos = [
        ("Sunset over mountains", "A breathtaking sunset over snow-capped mountains, golden hour, dramatic clouds, cinematic lighting, photorealistic", "Landscapes", ["nature","sunset","mountains","photorealistic"]),
        ("Cyberpunk city street", "Neon-lit cyberpunk street at night, rain reflections, holographic signs, crowds, blade runner aesthetic, 8K", "Sci-Fi", ["cyberpunk","neon","city","night"]),
        ("Fantasy forest spirit", "An ethereal forest spirit made of glowing leaves and mist, ancient trees, magical atmosphere, digital art", "Fantasy", ["fantasy","spirit","forest","magical"]),
        ("Portrait: warrior queen", "Portrait of a warrior queen, golden armor, fierce expression, dramatic lighting, oil painting style, detailed", "Characters", ["portrait","warrior","fantasy","oil-painting"]),
        ("Cozy library", "A cozy candlelit library with floor-to-ceiling bookshelves, leather armchairs, rain outside the window, warm atmosphere", "Interiors", ["cozy","library","interior","warm"]),
        ("Abstract fluid art", "Abstract fluid art, flowing colors of deep blue and gold, marble texture, high resolution, print quality", "Abstract", ["abstract","fluid","colorful","texture"]),
    ]
    for title, text, cat, tags in demos:
        db.execute(
            "INSERT INTO prompts (title,text,category,tags,image_url,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
            (title, text, cat, json.dumps(tags), "", now, now)
        )
    db.commit()
    return jsonify({"ok": True, "count": len(demos)})

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=7920, debug=False)
