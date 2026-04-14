import pytest
from PySide6.QtCore import Qt, QPointF
from PySide6.QtGui import QMouseEvent

from vaultapp.crypto import MouseEntropyMixer
from vaultapp.services import MouseEntropyService
from vaultapp.models import EntropyResult


@pytest.fixture
def mouse_move_events_fixture() -> tuple[QMouseEvent, QMouseEvent]:
    # QMouseEvent ctor varies across Qt versions, but this form works in Qt6/PySide6:
    return (QMouseEvent(
        QMouseEvent.Type.MouseMove,
        QPointF(0, 0),
        Qt.MouseButton.NoButton,  # button that caused the event (none for move)
        Qt.MouseButton.LeftButton,                  # currently pressed buttons
        Qt.KeyboardModifier.NoModifier,
    ),
        QMouseEvent(
            QMouseEvent.Type.MouseMove,
            QPointF(10, 0),
            Qt.MouseButton.NoButton,  # button that caused the event (none for move)
            Qt.MouseButton.LeftButton,  # currently pressed buttons
            Qt.KeyboardModifier.NoModifier,
        )
    )

def test_service_emits_progress_and_ready(qtbot):
    mixer = MouseEntropyMixer(target_bytes=32)
    service = MouseEntropyService(min_distance_px=10, mixer=mixer)

    progress_values = []
    service.progress_changed.connect(progress_values.append)

    service.start()
    assert service.is_running() is True

    with qtbot.waitSignal(service.entropy_ready, timeout=1000) as blocker:
        service.on_mouse_move(0.0, 0.0, collecting=True)
        service.on_mouse_move(10.0, 0.0, collecting=True)

    result = blocker.args[0]
    assert isinstance(result, EntropyResult)
    assert isinstance(result.data, (bytes, bytearray))
    assert len(result.data) == 32

    assert service.is_running() is False
    assert progress_values[-1] == 100


def test_service_adapter_emits_progress_and_ready(qtbot, mouse_move_events_fixture):
    mixer = MouseEntropyMixer(target_bytes=32)
    service = MouseEntropyService(min_distance_px=10, mixer=mixer)

    progress_values = []
    service.progress_changed.connect(progress_values.append)

    service.start()
    assert service.is_running() is True

    with qtbot.waitSignal(service.entropy_ready, timeout=1000) as blocker:
        service.on_mouse_move_event(mouse_move_events_fixture[0])
        service.on_mouse_move_event(mouse_move_events_fixture[1])

    result = blocker.args[0]
    assert isinstance(result, EntropyResult)
    assert isinstance(result.data, (bytes, bytearray))
    assert len(result.data) == 32

    assert service.is_running() is False
    assert progress_values[-1] == 100


def test_service_collecting_false_does_not_generate_entropy_and_progress(qtbot):
    mixer = MouseEntropyMixer(target_bytes=32)
    service = MouseEntropyService(min_distance_px=10, mixer=mixer)

    # mixer has no output initially
    assert mixer.last_output == b""

    service.start()

    service.on_mouse_move(0.0, 0.0, collecting=False)

    with pytest.raises(qtbot.TimeoutError):
        with qtbot.waitSignal(service.progress_changed, timeout=100):
            service.on_mouse_move(10.0, 0.0, collecting=False)

    assert mixer.last_output == b""


def test_service_stop_emits_stopped(qtbot):
    mixer = MouseEntropyMixer(target_bytes=32)
    service = MouseEntropyService(min_distance_px=10, mixer=mixer)

    service.start()

    with qtbot.waitSignal(service.stopped, timeout=1000):
        service.stop()

    assert service.is_running() is False


def test_service_ignores_moves_when_not_running(qtbot):
    mixer = MouseEntropyMixer(target_bytes=32)
    service = MouseEntropyService(min_distance_px=10, mixer=mixer)

    # nie startujemy
    with pytest.raises(qtbot.TimeoutError):
        with qtbot.waitSignal(service.progress_changed, timeout=100):
            service.on_mouse_move(0.0, 0.0, collecting=True)