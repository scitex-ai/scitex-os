"""Observe process lifetime without sending Windows console signals."""

import os
from pathlib import Path


def _windows_pid_alive(pid: int) -> bool:
    from _winapi import (
        SYNCHRONIZE,
        WAIT_TIMEOUT,
        CloseHandle,
        OpenProcess,
        WaitForSingleObject,
    )

    try:
        process = OpenProcess(SYNCHRONIZE, False, pid)
    except PermissionError:
        return True
    except OSError as exc:
        if exc.winerror == 87:  # ERROR_INVALID_PARAMETER: no such PID
            return False
        raise

    try:
        return WaitForSingleObject(process, 0) == WAIT_TIMEOUT
    finally:
        CloseHandle(process)


def pid_alive(pid: int) -> bool:
    """Check whether a positive process ID is still running.

    An inaccessible PID is treated as live. Linux zombies count as exited
    when procfs exposes their state. Windows checks a process handle
    without delivering a console event.
    """
    if not isinstance(pid, int) or pid <= 0:
        return False
    if os.name == "nt":
        return _windows_pid_alive(pid)

    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True

    try:
        stat = Path(f"/proc/{pid}/stat").read_text()
        return stat.rpartition(")")[2].split()[0] != "Z"
    except (OSError, IndexError):
        return True
