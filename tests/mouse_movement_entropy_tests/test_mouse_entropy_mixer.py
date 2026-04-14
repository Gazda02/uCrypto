# tests/test_mouse_entropy_mixer.py
import pytest

# dostosuj import do Twojej ścieżki
from vaultapp.crypto.mouse_entropy_mixer import MouseEntropyMixer


def test_mixer_is_deterministic_for_same_sequence():
    m1 = MouseEntropyMixer(target_bytes=32)
    m2 = MouseEntropyMixer(target_bytes=32)

    seq = [
        (10.0, 20.0, 1),
        (11.5, 21.5, 10),
        (99.0, 3.0, 123),
    ]

    out1 = None
    out2 = None
    for x, y, t in seq:
        out1 = m1.add_sample(x, y, t)
        out2 = m2.add_sample(x, y, t)

    assert out1 == out2
    assert len(out1) == 32
    assert m1.last_output == out1
    assert m2.last_output == out2


def test_mixer_changes_when_elapsed_time_changes():
    m = MouseEntropyMixer(target_bytes=32)

    a = m.add_sample(10.0, 20.0, 1)
    b = m.add_sample(10.0, 20.0, 2)  # only elapsed changed

    assert a != b


def test_mixer_changes_when_position_changes():
    m = MouseEntropyMixer(target_bytes=32)

    a = m.add_sample(10.0, 20.0, 1)
    b = m.add_sample(20.0, 10.0, 1)  # only elapsed changed

    assert a != b


def test_mixer_reset_restarts_stream():
    m = MouseEntropyMixer(target_bytes=32)

    first = m.add_sample(1.0, 2.0, 3)
    m.add_sample(4.0, 5.0, 6)

    m.reset()
    again = m.add_sample(1.0, 2.0, 3)

    assert first == again