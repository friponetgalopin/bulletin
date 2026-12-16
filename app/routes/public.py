"""Pages publiques. Un fichier par zone (public.py, admin.py…), trois sortes de routes :
page complète, fragment HTMX (/partials/…), action de formulaire (POST → 303 ou re-rendu avec erreur)."""

import re
import sqlite3
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException, Request

from app import config, db, journal
from app.web import render

router = APIRouter()


@router.get("/")
def une(request: Request, conn: sqlite3.Connection = Depends(db.get_db)):
    return _page(request, conn, None)


@router.get("/numero/{jour}")
def ancien_numero(jour: str, request: Request, conn: sqlite3.Connection = Depends(db.get_db)):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", jour):
        raise HTTPException(404)
    return _page(request, conn, jour)


# raccourci : édition d'essai du 16 décembre pour la revue de Fripon (base à part, `uv run bulletin essai`), à retirer
def _essai():
    essai = config.DATA_DIR / "essai.sqlite3"
    if not essai.exists():
        raise HTTPException(404)
    conn = db.connect(essai)
    try:
        yield conn
    finally:
        conn.close()


@router.get("/essai")
def une_essai(request: Request, conn: sqlite3.Connection = Depends(_essai)):
    return _page(request, conn, None, "/essai")


@router.get("/essai/numero/{jour}")
def ancien_numero_essai(jour: str, request: Request, conn: sqlite3.Connection = Depends(_essai)):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", jour):
        raise HTTPException(404)
    return _page(request, conn, jour, "/essai")


def _page(request: Request, conn: sqlite3.Connection, jour: str | None, base: str = ""):
    n = journal.numero(conn, jour)
    if n is None and jour is not None:
        raise HTTPException(404)
    bilan = None
    if n and n["notes"]:
        from app import note  # écrite par l'agent de la règle, contrat dans BRIEF-REGLE.md

        bilan = note.bilan(n["notes"])
    en_retard = jour is None and n is not None and n["jour"] < datetime.now(UTC).date().isoformat()
    matin = datetime.now(config.TZ).hour < 9
    return render(request, "index.html", n=n, bilan=bilan, en_retard=en_retard, matin=matin, base=base)
