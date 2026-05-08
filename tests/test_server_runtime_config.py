from __future__ import annotations

from services.task_runtime import TaskRuntime
import main


def test_task_runtime_reads_parallelism_from_environment(monkeypatch):
    monkeypatch.setenv("MAX_PARALLEL_TASKS", "7")
    monkeypatch.setenv("MAX_PARALLEL_PER_PLATFORM", "2")
    monkeypatch.setenv("TASK_RUNTIME_POLL_INTERVAL", "1.25")

    runtime = TaskRuntime.from_env()

    assert runtime.max_parallel_tasks == 7
    assert runtime.max_parallel_per_platform == 2
    assert runtime.poll_interval == 1.25


def test_task_runtime_uses_safe_defaults_for_invalid_environment(monkeypatch):
    monkeypatch.setenv("MAX_PARALLEL_TASKS", "0")
    monkeypatch.setenv("MAX_PARALLEL_PER_PLATFORM", "-4")
    monkeypatch.setenv("TASK_RUNTIME_POLL_INTERVAL", "bad")

    runtime = TaskRuntime.from_env()

    assert runtime.max_parallel_tasks == 3
    assert runtime.max_parallel_per_platform == 1
    assert runtime.poll_interval == 0.5


def test_solver_auto_start_can_be_disabled(monkeypatch):
    monkeypatch.setenv("AUTO_START_SOLVER", "false")

    assert main._should_auto_start_solver() is False
