import importlib

import pytest

import app as app_module
from db import init_db


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DB_PATH", str(tmp_path / "test.db"))
    init_db()
    app_module.app.config.update(TESTING=True)
    return app_module.app.test_client()


def valid_event(**overrides):
    event = {
        "baslik": "İstanbul'un Fethi",
        "kategori": "Osmanlı Tarihi",
        "yil": 1453,
        "aciklama": "İstanbul'un fethiyle yeni bir dönem başladı.",
    }
    event.update(overrides)
    return event


def test_t1_empty_event_list_returns_empty_array(client):
    response = client.get("/api/olaylar")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == []


def test_t2_valid_post_returns_created_event_with_id(client):
    event = valid_event()

    response = client.post("/api/olaylar", json=event)

    assert response.status_code == 201
    assert response.is_json
    created = response.get_json()
    assert isinstance(created["id"], int)
    assert created["baslik"] == event["baslik"]
    assert created["kategori"] == event["kategori"]
    assert created["yil"] == event["yil"]
    assert created["aciklama"] == event["aciklama"]


def test_t3_post_without_title_returns_json_error(client):
    event = valid_event()
    del event["baslik"]

    response = client.post("/api/olaylar", json=event)

    assert response.status_code == 400
    assert response.is_json
    assert response.get_json()["hata"]


def test_t4_missing_event_returns_json_404(client):
    response = client.get("/api/olaylar/9999")

    assert response.status_code == 404
    assert response.is_json
    assert response.get_json()["hata"]


def test_t5_put_updates_event_and_get_returns_changes(client):
    created = client.post("/api/olaylar", json=valid_event()).get_json()
    updated_event = valid_event(
        kategori="Antlaşma",
        aciklama="Güncellenmiş kısa açıklama.",
    )

    update_response = client.put(
        f"/api/olaylar/{created['id']}",
        json=updated_event,
    )
    get_response = client.get(f"/api/olaylar/{created['id']}")

    assert update_response.status_code == 200
    assert update_response.is_json
    assert get_response.status_code == 200
    assert get_response.get_json()["kategori"] == "Antlaşma"
    assert get_response.get_json()["aciklama"] == "Güncellenmiş kısa açıklama."


def test_t6_delete_removes_event(client):
    created = client.post("/api/olaylar", json=valid_event()).get_json()

    delete_response = client.delete(f"/api/olaylar/{created['id']}")
    get_response = client.get(f"/api/olaylar/{created['id']}")

    assert delete_response.status_code == 204
    assert delete_response.data == b""
    assert get_response.status_code == 404
    assert get_response.is_json
    assert get_response.get_json()["hata"]


def test_t7_search_matches_mixed_case_title_fragment(client):
    client.post("/api/olaylar", json=valid_event())
    client.post(
        "/api/olaylar",
        json=valid_event(baslik="Ankara Savaşı", yil=1402),
    )

    response = client.get("/api/olaylar?q=fEtH")

    assert response.status_code == 200
    assert response.is_json
    events = response.get_json()
    assert len(events) == 1
    assert events[0]["baslik"] == "İstanbul'un Fethi"


def test_t8_records_persist_after_recreating_app(client):
    event = valid_event(baslik="Kalıcılık Deneme Kaydı")
    created = client.post("/api/olaylar", json=event).get_json()

    recreated_app_module = importlib.reload(app_module)
    recreated_app_module.app.config.update(TESTING=True)
    recreated_client = recreated_app_module.app.test_client()
    response = recreated_client.get(f"/api/olaylar/{created['id']}")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json()["baslik"] == event["baslik"]


def test_t9_malformed_json_returns_json_error(client):
    response = client.post(
        "/api/olaylar",
        data='{"baslik":',
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.is_json
    assert response.get_json()["hata"]


def test_t10_api_root_returns_name_and_endpoint_list(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    data = response.get_json()
    assert data["ad"] == "Eren'in Tarih REST API'si"
    assert isinstance(data["endpointler"], list)
    assert any(endpoint["path"] == "/api/olaylar" for endpoint in data["endpointler"])
