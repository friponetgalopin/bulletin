import html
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
        conn.execute(
            "INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))",
            (s, auj.isoformat(), base * 1.02, base * 1.02),
        )
    conn.execute("INSERT INTO editions VALUES (?, 'Ça repart', 0.8)", (hier,))
    conn.execute("INSERT INTO editions VALUES (?, 'Calme plat', 0.8)", (auj.isoformat(),))
    conn.execute("INSERT INTO budget VALUES (?, 900, 2, 0, '[]')", (hier,))
    conn.execute(
        """INSERT INTO budget VALUES (?, 850, 2, 5, '[{"action": "acheter", "crypto": "ETH", "montant": 50}]')""",
        (auj.isoformat(),),
    )
    r = client.get("/")
    assert "<span>numéro</span> 2" in r.text and "Calme plat" in r.text
    assert "<b>Bitcoin</b>" in r.text and 'tampon gagne">Gagné' in r.text  # pari +1 %, réel +2 % : plus près
    assert "+1,0\u00a0%" in r.text and "+2,0\u00a0%" in r.text
    assert (
        "<span>Bulletin</span> <strong>2</strong>" in r.text
        and "<span>Rien ne bouge</span> <strong>0</strong>" in r.text
    )
    assert 'class="f2"' in r.text  # la forme : hier, 2 paris sur 2
    assert "Visé 81\u00a0€, fini à 82\u00a0€." in r.text  # 101 $ et 102 $ à 0,8 € le dollar
    # aux clôtures d'hier (102 $ et 10,2 $ à 0,8) : 850 + 2 × 81,6 + 5 × 8,16 ; gardé : 500 € à 80 € et à 8 €
    assert "1\u202f054\u00a0€" in r.text and "il en vaudrait 1\u202f020\u00a0€" in r.text
    assert "acheter 50\u00a0€ d'ether" in html.unescape(r.text)
    assert client.get(f"/numero/{hier}").status_code == 200
    assert client.get("/numero/2001-01-01").status_code == 404
    assert client.get("/numero/pas-une-date").status_code == 404


def test_pas_d_edition_d_essai_sans_sa_base(client):
    assert client.get("/essai").status_code == 404


def test_paris_ca_ne_bougera_pas(client, conn, note):
    """À 3 contre 3, le pari est la veille : « = » dans le prono, égalité hier, case « nul » dans la forme."""
    auj = datetime.now(UTC).date()
    hier, avant = (auj - timedelta(days=1)).isoformat(), (auj - timedelta(days=2)).isoformat()
    for s, base in (("BTC", 100.0), ("ETH", 10.0)):
        conn.execute("INSERT INTO prix VALUES (?, ?, ?)", (s, avant, base))
        conn.execute("INSERT INTO prix VALUES (?, ?, ?)", (s, hier, base * 1.02))
        conn.execute("INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))", (s, hier, base, base))
        conn.execute("INSERT INTO paris VALUES (?, ?, ?, ?, 'test', datetime('now'))", (s, auj.isoformat(), 102, 102))
    for j in (hier, auj.isoformat()):
        conn.execute("INSERT INTO editions VALUES (?, 'Rien à signaler', 0.8)", (j,))
        conn.execute("INSERT INTO budget VALUES (?, 1000, 0, 0, '[]')", (j,))
    r = client.get("/")
    assert r.status_code == 200
    assert "reste à <strong>" in r.text and '<span aria-hidden="true">=</span>' in r.text
    assert 'tampon">Égalité' in r.text and "Hier <span>nul</span>" in r.text
    assert 'class="nul"' in r.text
