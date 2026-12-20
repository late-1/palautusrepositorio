import sys
from pathlib import Path

import pytest


SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from tekoaly_parannettu import TekoalyParannettu


@pytest.mark.parametrize(
    ("history", "expected_move"),
    [
        (["k", "k", "k", "p", "k", "p", "k", "p", "k"], "s"),
        (["k", "k", "p", "k", "s", "k", "p", "k", "s", "k", "s", "k"], "k"),
        (["k", "p", "k", "s", "k"], "k"),
    ],
)
def test_chooses_counter_to_most_common_following_move(history, expected_move):
    tekoaly = TekoalyParannettu(len(history))
    for siirto in history:
        tekoaly.aseta_siirto(siirto)

    assert tekoaly.anna_siirto() == expected_move
