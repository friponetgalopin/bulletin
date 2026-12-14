"""CLI de prod : `uv run bulletin serve|init`. stack-deploy appelle `init` à chaque déploiement, systemd `serve`."""

import argparse

from app import config, db


def main() -> None:
    parser = argparse.ArgumentParser(prog="bulletin")
    sub = parser.add_subparsers(dest="cmd", required=True)
    serve = sub.add_parser("serve", help="lance le serveur")
    serve.add_argument("--host", default=config.HOST)
    serve.add_argument("--port", type=int, default=config.PORT)
    sub.add_parser("init", help="crée ou met à jour la base (idempotent)")
    sub.add_parser("prix", help="télécharge les clôtures BTC et ETH manquantes")
    sub.add_parser("backtest", help="règle les variantes sur 2017-2021 et juge sur 2022-2026")
    args = parser.parse_args()

    if args.cmd == "init":
        db.init()
        print(f"✔ Base prête : {config.DB_PATH}")
    elif args.cmd == "prix":
        from app import prix

        conn = db.connect()
        print(f"✔ {prix.mettre_a_jour(conn)} jours ajoutés")
        conn.close()
    elif args.cmd == "backtest":
        from app import backtest, prix

        conn = db.connect()
        print(backtest.rapport(*prix.series(conn)))
        conn.close()
    elif args.cmd == "serve":
        import uvicorn

        uvicorn.run("app.main:app", host=args.host, port=args.port, proxy_headers=True, forwarded_allow_ips="127.0.0.1")
