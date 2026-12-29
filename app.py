"""Flask API for historical events."""

import sqlite3

from flask import Flask, jsonify, render_template, request

from db import get_db, init_db


app = Flask(__name__)


def _json_error(message: str, status: int):
    return jsonify({"hata": message}), status


def _event_from_row(row: sqlite3.Row) -> dict:
    return dict(row)


def _parse_event_payload() -> dict:
    if not request.is_json:
        raise ValueError("İstek gövdesi JSON olmalıdır.")

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        raise ValueError("JSON nesnesi gönderilmelidir.")

    event = {}
    for field in ("baslik", "kategori", "aciklama"):
        value = payload.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"'{field}' alanı zorunludur ve boş olamaz.")
        event[field] = value.strip()

    if len(event["baslik"]) > 200:
        raise ValueError("'baslik' en fazla 200 karakter olabilir.")

    year = payload.get("yil")
    if year is not None:
        if isinstance(year, bool) or not isinstance(year, int):
            raise ValueError("'yil' tam sayı olmalı veya null gönderilmelidir.")
        if not 1000 <= year <= 2026:
            raise ValueError("'yil' 1000 ile 2026 arasında olmalıdır.")
    event["yil"] = year
    return event


@app.get("/")
def api_index():
    return jsonify(
        {
            "ad": "Eren'in Tarih REST API'si",
            "aciklama": "Tarihi olay kayıtlarına erişmek ve kayıtları yönetmek için REST API.",
            "arayuz": "/site",
            "endpointler": [
                {"method": "GET", "path": "/", "aciklama": "API bilgileri"},
                {"method": "GET", "path": "/site", "aciklama": "Web arayüzü"},
                {"method": "GET", "path": "/api/olaylar", "aciklama": "Olayları listele ve başlıkta ara"},
                {"method": "GET", "path": "/api/olaylar/<id>", "aciklama": "Tek olayı getir"},
                {"method": "POST", "path": "/api/olaylar", "aciklama": "Yeni olay oluştur"},
                {"method": "PUT", "path": "/api/olaylar/<id>", "aciklama": "Olayı güncelle"},
                {"method": "DELETE", "path": "/api/olaylar/<id>", "aciklama": "Olayı sil"},
            ],
        }
    )


@app.get("/site")
def site():
    return render_template("index.html")


@app.get("/api/olaylar")
def list_events():
    query = request.args.get("q", "").strip().casefold()
    with get_db() as connection:
        rows = connection.execute(
            "SELECT id, baslik, kategori, yil, aciklama, olusturma FROM olay ORDER BY id"
        ).fetchall()

    events = [_event_from_row(row) for row in rows]
    if query:
        events = [event for event in events if query in event["baslik"].casefold()]
    return jsonify(events)


@app.get("/api/olaylar/<int:event_id>")
def get_event(event_id: int):
    with get_db() as connection:
        row = connection.execute(
            "SELECT id, baslik, kategori, yil, aciklama, olusturma FROM olay WHERE id = ?",
            (event_id,),
        ).fetchone()

    if row is None:
        return _json_error("Olay bulunamadı.", 404)
    return jsonify(_event_from_row(row))


@app.post("/api/olaylar")
def create_event():
    try:
        event = _parse_event_payload()
    except ValueError as error:
        return _json_error(str(error), 400)

    with get_db() as connection:
        cursor = connection.execute(
            "INSERT INTO olay (baslik, kategori, yil, aciklama) VALUES (?, ?, ?, ?)",
            (event["baslik"], event["kategori"], event["yil"], event["aciklama"]),
        )
        row = connection.execute(
            "SELECT id, baslik, kategori, yil, aciklama, olusturma FROM olay WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
    return jsonify(_event_from_row(row)), 201


@app.put("/api/olaylar/<int:event_id>")
def update_event(event_id: int):
    with get_db() as connection:
        existing = connection.execute(
            "SELECT id FROM olay WHERE id = ?", (event_id,)
        ).fetchone()
        if existing is None:
            return _json_error("Olay bulunamadı.", 404)

        try:
            event = _parse_event_payload()
        except ValueError as error:
            return _json_error(str(error), 400)

        cursor = connection.execute(
            """
            UPDATE olay
            SET baslik = ?, kategori = ?, yil = ?, aciklama = ?
            WHERE id = ?
            """,
            (event["baslik"], event["kategori"], event["yil"], event["aciklama"], event_id),
        )
        if cursor.rowcount == 0:
            return _json_error("Olay bulunamadı.", 404)
        row = connection.execute(
            "SELECT id, baslik, kategori, yil, aciklama, olusturma FROM olay WHERE id = ?",
            (event_id,),
        ).fetchone()
    return jsonify(_event_from_row(row))


@app.delete("/api/olaylar/<int:event_id>")
def delete_event(event_id: int):
    with get_db() as connection:
        cursor = connection.execute("DELETE FROM olay WHERE id = ?", (event_id,))
        if cursor.rowcount == 0:
            return _json_error("Olay bulunamadı.", 404)
    return app.response_class(status=204, mimetype="application/json")


@app.errorhandler(404)
def not_found(_error):
    return _json_error("İstenen kaynak bulunamadı.", 404)


@app.errorhandler(405)
def method_not_allowed(_error):
    return _json_error("Bu HTTP yöntemi bu kaynak için desteklenmiyor.", 405)


@app.errorhandler(500)
def internal_server_error(_error):
    return _json_error("Beklenmeyen sunucu hatası.", 500)


if __name__ == "__main__":
    init_db()
    app.run()
