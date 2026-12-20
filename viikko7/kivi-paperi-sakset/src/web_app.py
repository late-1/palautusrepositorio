import os
import sys
import uuid
from pathlib import Path

from flask import Flask, redirect, render_template, request, session


SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


VALID_MOVES = ("k", "p", "s")
MODES = {
    "pvp": "Pelaaja vs. pelaaja",
    "easy": "Helppo tekoaly",
    "improved": "Parannettu tekoaly",
}


class WebPeli:
    def __init__(self, mode):
        self.mode = mode
        self.tuomari = Tuomari()
        self.edellinen_kierros = None

        if mode == "easy":
            self.tekoaly = Tekoaly()
        elif mode == "improved":
            self.tekoaly = TekoalyParannettu(10)
        else:
            self.tekoaly = None

    def pelaa_kierros(self, ensimmaisen_siirto, tokan_siirto=None):
        if self.tuomari.peli_paattynyt():
            return False

        if ensimmaisen_siirto not in VALID_MOVES:
            return False

        if self.mode == "pvp":
            if tokan_siirto not in VALID_MOVES:
                return False
        else:
            if self.tekoaly is None:
                return False

            tokan_siirto = self.tekoaly.anna_siirto()
            self.tekoaly.aseta_siirto(ensimmaisen_siirto)

        self.tuomari.kirjaa_siirto(ensimmaisen_siirto, tokan_siirto)
        self.edellinen_kierros = {
            "ensimmainen": ensimmaisen_siirto,
            "toinen": tokan_siirto,
        }
        return True

    def tilanne(self):
        return {
            "ekan_pisteet": self.tuomari.ekan_pisteet,
            "tokan_pisteet": self.tuomari.tokan_pisteet,
            "tasapelit": self.tuomari.tasapelit,
            "paattynyt": self.tuomari.peli_paattynyt(),
            "voittaja": self.tuomari.voittaja(),
        }


pelit = {}


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "kivi-paperi-sakset-development"
    )

    if test_config:
        app.config.update(test_config)

    def hae_peli():
        peli_id = session.get("peli_id")
        peli = pelit.get(peli_id)

        if peli is None:
            peli_id = str(uuid.uuid4())
            peli = WebPeli("pvp")
            pelit[peli_id] = peli
            session["peli_id"] = peli_id

        return peli

    @app.route("/", methods=["GET"])
    def index():
        peli = hae_peli()
        return render_template(
            "index.html",
            mode=peli.mode,
            modes=MODES,
            tilanne=peli.tilanne(),
            edellinen_kierros=peli.edellinen_kierros,
            peli_paattynyt=peli.tuomari.peli_paattynyt(),
            voittaja=peli.tuomari.voittaja(),
            kierroshistoria=list(reversed(peli.tuomari.kierroshistoria)),
        )

    @app.route("/new", methods=["POST"])
    def new_game():
        mode = request.form.get("mode")
        if mode not in MODES:
            mode = "pvp"

        vanha_id = session.get("peli_id")
        if vanha_id:
            pelit.pop(vanha_id, None)

        peli_id = str(uuid.uuid4())
        pelit[peli_id] = WebPeli(mode)
        session["peli_id"] = peli_id
        return redirect("/")

    @app.route("/round", methods=["POST"])
    def play_round():
        peli = hae_peli()
        ensimmaisen_siirto = request.form.get("ensimmaisen_siirto")
        tokan_siirto = request.form.get("tokan_siirto")

        peli.pelaa_kierros(ensimmaisen_siirto, tokan_siirto)
        return redirect("/")

    return app


app = create_app()


if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "1").lower() in ("1", "true", "yes")
    app.run(host="127.0.0.1", port=5001, debug=debug)
