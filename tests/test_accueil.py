import sys
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest


@pytest.fixture
def note(monkeypatch):
    """Barème factice : gagné si le pari tombe plus près que « rien ne bouge »."""

    def noter(pari, veille, reel):
        e, n = abs(pari - reel) / reel, abs(veille - reel) / reel
        return {"ecart_pct": e, "ecart_naif_pct": n, "gagne": None if e == n else e < n}

    def bilan(notes):
        return {"gagnes": sum(n["gagne"] is True for n in notes), "joues": sum(n["gagne"] is not None for n in notes)}

    monkeypatch.setitem(sys.modules, "app.note", SimpleNamespace(noter=noter, bilan=bilan))


def test_premiere_visite_sans_pari(client, note):
    r = client.get("/")
    assert r.status_code == 200
    assert "Premier bulletin demain matin" in r.text


def test_bulletin_du_jour_et_bulletin_note(client, conn, note):
    auj = datetime.now(UTC).date()
    hier, avant = (auj - timedelta(days=1)).isoformat(), (auj - timedelta(days=2)).isoformat()
    for s, base in (("BTC", 100.0), ("ETH", 10.0)):
        conn.execute("INSERT INTO prix VALUES (?, ?, ?)", (s, avant, base))
        conn.execute("INSERT INTO prix VALUES (?, ?, ?)", (s, hier, base * 1.02))
        conn.execute("INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))", (s, hier, base * 1.01, base))
        conn.execute("INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))", (s, auj.isoformat(), 1, 1))
    r = client.get("/")
    assert "Noté demain matin" in r.text
    assert "Gagné" in r.text  # pari à +1 %, réel à +2 % : plus près que « rien ne bouge »
    assert "2 paris gagnés sur 2" in r.text
