"""Pages publiques. Un fichier par zone (public.py, admin.py…), trois sortes de routes :
page complète, fragment HTMX (/partials/…), action de formulaire (POST → 303 ou re-rendu avec erreur)."""

import sqlite3
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, Request

from app import config, db, paris
from app.web import render

router = APIRouter()


@router.get("/")
def home(request: Request, conn: sqlite3.Connection = Depends(db.get_db)):
    tous = paris.bulletins(conn)
    aujourdhui = datetime.now(UTC).date().isoformat()
    du_jour = tous[0] if tous and tous[0]["jour"] == aujourdhui else None
    hier = next((b for b in tous if b["resultat"] is not None), None)
    notes = [ligne["note"] for b in tous for ligne in b["lignes"] if ligne["note"]]
    cases = {
        s: [next((ligne for ligne in b["lignes"] if ligne["symbole"] == s), None) for b in reversed(tous)]
        for s in ("BTC", "ETH")
    }
    return render(
        request,
        "index.html",
        du_jour=du_jour,
        hier=hier,
        bilan=_bilan(notes),
        cases=cases,
        matin=datetime.now(config.TZ).hour < 9,
    )


def _bilan(notes: list[dict]) -> dict | None:
    if not notes:
        return None
    from app import note  # écrite par l'agent de la règle, contrat dans BRIEF-REGLE.md

    return note.bilan(notes)
