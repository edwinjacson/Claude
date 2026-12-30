"""Tests for first_call.py: the script prints only the text blocks of the model reply.

The real API is never called. `anthropic` and `dotenv` are replaced with stubs
before the script runs, so the tests need no network, key or installed SDK.
"""

import runpy
import sys
import types
from pathlib import Path
from types import SimpleNamespace

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "first_call.py"


def _fake_response(content):
    return SimpleNamespace(
        content=content,
        stop_reason="end_turn",
        usage=SimpleNamespace(input_tokens=12, output_tokens=7),
        _request_id="req_test",
    )


@pytest.fixture
def run_script(monkeypatch):
    """Run first_call.py with a stubbed client that returns the given response."""

    def _run(response):
        calls = []

        class FakeMessages:
            def create(self, **kwargs):
                calls.append(kwargs)
                return response

        class FakeAnthropic:
            def __init__(self, *args, **kwargs):
                self.messages = FakeMessages()

        fake_anthropic = types.ModuleType("anthropic")
        fake_anthropic.Anthropic = FakeAnthropic
        fake_dotenv = types.ModuleType("dotenv")
        fake_dotenv.load_dotenv = lambda *args, **kwargs: True

        monkeypatch.setitem(sys.modules, "anthropic", fake_anthropic)
        monkeypatch.setitem(sys.modules, "dotenv", fake_dotenv)

        runpy.run_path(str(SCRIPT), run_name="__main__")
        return calls

    return _run


def test_prints_only_text_blocks(run_script, capsys):
    response = _fake_response(
        [
            SimpleNamespace(type="thinking", thinking="hidden reasoning"),
            SimpleNamespace(type="text", text="An API key is a secret token."),
            SimpleNamespace(type="text", text="Send it with each request."),
        ]
    )

    run_script(response)

    out = capsys.readouterr().out
    assert out.splitlines()[:2] == [
        "An API key is a secret token.",
        "Send it with each request.",
    ]
    assert "hidden reasoning" not in out


def test_prints_stop_reason_and_token_usage(run_script, capsys):
    response = _fake_response([SimpleNamespace(type="text", text="ok")])

    run_script(response)

    out = capsys.readouterr().out
    assert "stop_reason: end_turn" in out
    assert "tokens in: 12 out: 7" in out
    assert "request id: req_test" in out


def test_sends_expected_request(run_script):
    calls = run_script(_fake_response([SimpleNamespace(type="text", text="ok")]))

    assert len(calls) == 1
    request = calls[0]
    assert request["model"] == "claude-haiku-5-5"
    assert request["max_tokens"] == 200
    assert request["thinking"] == {"type": "disabled"}
    assert request["messages"][0]["role"] == "user"
