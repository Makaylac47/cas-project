"""Behavioral tests for the clap/silence DFA in cas.py.

Run with: python -m pytest -v -s test_cas.py

Each parameter is a separately reported pytest case. With -s, the suite prints
its expected and actual acceptance result for every input sequence.
"""

import pytest

from cas import dfa


# Acceptance is determined by the number of "clap" symbols modulo four:
# remainders 2 and 3 end in final states q2 and q3; remainders 0 and 1 do not.
# The sequences also exercise each transition, including each state's silence
# self-loop and each clap edge (q0->q1->q2->q3->q0).
CASES = [
    pytest.param([], False, id="empty-input-starts-in-nonfinal-q0"),
    pytest.param(["silence"], False, id="q0-silence-loop"),
    pytest.param(["clap"], False, id="q0-clap-to-q1"),
    pytest.param(["clap", "silence"], False, id="q1-silence-loop"),
    pytest.param(["clap", "clap"], True, id="q1-clap-to-final-q2"),
    pytest.param(["clap", "clap", "silence"], True, id="q2-silence-loop"),
    pytest.param(["clap"] * 3, True, id="q2-clap-to-final-q3"),
    pytest.param(["clap"] * 3 + ["silence"], True, id="q3-silence-loop"),
    pytest.param(["clap"] * 4, False, id="q3-clap-wraps-to-q0"),
    pytest.param(["clap"] * 4 + ["silence"], False, id="q0-loop-after-wrap"),
    pytest.param(["clap", "silence", "clap"], True, id="mixed-input-reaches-q2"),
    pytest.param(["clap", "clap", "silence", "clap"], True, id="q2-loop-then-q3"),
    pytest.param(["clap"] * 3 + ["silence", "clap"], False, id="q3-loop-then-wrap-to-q0"),
    pytest.param(["clap"] * 5, False, id="one-clap-after-wrap-ends-q1"),
    pytest.param(["clap"] * 6, True, id="two-clap-remainder-ends-q2"),
    pytest.param(["clap"] * 7, True, id="three-clap-remainder-ends-q3"),
    pytest.param(["clap"] * 8, False, id="two-complete-cycles-end-q0"),
    pytest.param(["silence"] * 20, False, id="long-silence-only-edge-case"),
    pytest.param(["clap"] + ["silence"] * 20, False, id="long-silence-in-q1"),
    pytest.param(["clap"] * 2 + ["silence"] * 20, True, id="long-silence-in-q2"),
    pytest.param(["clap"] * 3 + ["silence"] * 20, True, id="long-silence-in-q3"),
    pytest.param(["clap", "silence", "clap", "silence", "clap"], True, id="interleaved-three-claps"),
    pytest.param(["clap", "silence"] * 4, False, id="interleaved-four-claps-wraps"),
    pytest.param(["clap"] * 10, True, id="ten-claps-remainder-two"),
    pytest.param(["clap"] * 11, True, id="eleven-claps-remainder-three"),
]


@pytest.mark.parametrize(("symbols", "expected"), CASES)
def test_dfa_acceptance(symbols, expected):
    actual = dfa.accepts_input(symbols)
    print(f"input={symbols!r} | expected={expected} | actual={actual}")
    assert actual == expected
