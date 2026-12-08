"""Exercise process liveness against real children."""

import subprocess
import sys
import time
from pathlib import Path

import pytest

from scitex_os import pid_alive


def test_running_child_can_still_respond_after_liveness_probe():
    # Arrange
    with subprocess.Popen(
        [sys.executable, "-I", "-S", "-c", "print(input())"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
    ) as child:
        try:
            # Act
            running = pid_alive(child.pid)
            output, _ = child.communicate("still running\n", timeout=15)
        finally:
            if child.poll() is None:
                child.kill()

        # Assert
        assert (running, child.returncode, output) == (True, 0, "still running\n")


def test_reaped_child_is_not_running():
    # Arrange
    with subprocess.Popen([sys.executable, "-I", "-S", "-c", "pass"]) as child:
        child.wait(timeout=15)

    # Act
    running = pid_alive(child.pid)

    # Assert
    assert not running


def test_non_positive_pid_is_not_running():
    # Arrange
    pid = 0

    # Act
    running = pid_alive(pid)

    # Assert
    assert not running


@pytest.fixture
def zombie_pid():
    if not sys.platform.startswith("linux") or not Path("/proc").is_dir():
        pytest.skip("zombie detection requires Linux procfs")

    with subprocess.Popen([sys.executable, "-I", "-S", "-c", "pass"]) as child:
        try:
            stat = Path(f"/proc/{child.pid}/stat")
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                state = stat.read_text().rpartition(")")[2].split()[0]
                if state == "Z":
                    yield child.pid
                    return
                time.sleep(0.02)
            pytest.fail(f"Child {child.pid} did not reach zombie state")
        finally:
            if child.poll() is None:
                child.kill()
            child.wait(timeout=15)


def test_zombie_child_is_not_running_before_reaping(zombie_pid):
    # Arrange
    pid = zombie_pid

    # Act
    running = pid_alive(pid)

    # Assert
    assert not running
