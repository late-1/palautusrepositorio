import sys
from pathlib import Path


SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from web_app import pelit, create_app


def setup_function():
    pelit.clear()


def test_player_vs_player_tie_updates_score():
    app = create_app({"TESTING": True})

    with app.test_client() as client:
        client.post("/new", data={"mode": "pvp"})
        response = client.post(
            "/round",
            data={"ensimmaisen_siirto": "k", "tokan_siirto": "k"},
        )

        assert response.status_code == 302
        page = client.get("/")
        assert b"Tasapelit: 1" in page.data
        assert b"Edellinen kierros" in page.data


def test_easy_ai_plays_a_round():
    app = create_app({"TESTING": True})

    with app.test_client() as client:
        client.post("/new", data={"mode": "easy"})
        response = client.post(
            "/round",
            data={"ensimmaisen_siirto": "k"},
        )

        assert response.status_code == 302
        page = client.get("/")
        assert b"Toinen pelaaja: p" in page.data
        assert b"Tasapelit:" in page.data


def test_game_continues_at_three_two_and_ends_at_four_two():
    app = create_app({"TESTING": True})

    with app.test_client() as client:
        client.post("/new", data={"mode": "pvp"})

        for first_move, second_move in (
            ("k", "s"),
            ("k", "p"),
            ("k", "s"),
            ("k", "p"),
            ("k", "s"),
        ):
            client.post(
                "/round",
                data={
                    "ensimmaisen_siirto": first_move,
                    "tokan_siirto": second_move,
                },
            )

        page = client.get("/")
        html = page.get_data(as_text=True)
        assert "Peli päättyi" not in html
        assert "Pelaa kierros" in html
        assert "Ensimmäinen pelaaja: 3" in html
        assert "Toinen pelaaja / tekoaly: 2" in html

        client.post(
            "/round",
            data={"ensimmaisen_siirto": "k", "tokan_siirto": "s"},
        )

        page = client.get("/")
        html = page.get_data(as_text=True)
        assert "Peli päättyi" in html
        assert "Voittaja: Ensimmäinen pelaaja" in html
        assert "Ensimmäinen pelaaja: 4" in html
        assert "Toinen pelaaja / tekoaly: 2" in html
        assert "Pelaa kierros" not in html

        client.post(
            "/round",
            data={"ensimmaisen_siirto": "k", "tokan_siirto": "k"},
        )

        page = client.get("/")
        html = page.get_data(as_text=True)
        assert "Ensimmäinen pelaaja: 4" in html
        assert "Tasapelit: 0" in html


def test_round_history_is_newest_first_and_resets_for_new_game():
    app = create_app({"TESTING": True})

    with app.test_client() as client:
        client.post("/new", data={"mode": "pvp"})

        client.post(
            "/round",
            data={"ensimmaisen_siirto": "k", "tokan_siirto": "k"},
        )
        client.post(
            "/round",
            data={"ensimmaisen_siirto": "k", "tokan_siirto": "s"},
        )

        html = client.get("/").get_data(as_text=True)
        assert "Tasapeli" in html
        assert "Ensimmäinen pelaaja" in html
        assert html.index("<td>2</td>") < html.index("<td>1</td>")

        client.post("/new", data={"mode": "pvp"})

        html = client.get("/").get_data(as_text=True)
        assert "Ei pelattuja kierroksia." in html
