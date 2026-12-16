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


def test_premiere_visite_sans_numero(client, note):
    r = client.get("/")
    assert r.status_code == 200
    assert "Premier numéro demain matin" in r.text


def test_numero_du_jour_et_verdict_d_hier(client, conn, note):
    auj = datetime.now(UTC).date()
    hier, avant = (auj - timedelta(days=1)).isoformat(), (auj - timedelta(days=2)).isoformat()
    for s, base in (("BTC", 100.0), ("ETH", 10.0)):
        conn.execute("INSERT INTO prix VALUES (?, ?, ?)", (s, avant, base))
        conn.execute("INSERT INTO prix VALUES (?, ?, ?)", (s, hier, base * 1.02))
        conn.execute("INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))", (s, hier, base * 1.01, base))
        conn.execute("INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))", (s, auj.isoformat(), 1, 1))
    conn.execute("INSERT INTO editions VALUES (?, 'Ça repart')", (hier,))
    conn.execute("INSERT INTO editions VALUES (?, 'Calme plat')", (auj.isoformat(),))
    r = client.get("/")
    assert "N° 2" in r.text and "Calme plat" in r.text
    assert "Bitcoin : gagné." in r.text  # pari à +1 %, réel à +2 % : plus près que « rien ne bouge »
    assert "2 – 0" in r.text
    assert client.get(f"/numero/{hier}").status_code == 200
    assert client.get("/numero/2001-01-01").status_code == 404
    assert client.get("/numero/pas-une-date").status_code == 404
