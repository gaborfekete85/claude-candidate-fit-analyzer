"""Fake Anthropic client/response objects for offline testing.

None of the pipeline tests call the live API — every script takes its
`anthropic.Anthropic` client as an argument, so tests inject these fakes
instead.
"""

from __future__ import annotations

import copy
from typing import Any, Iterator


class FakeUsage:
    def __init__(self, input_tokens: int = 10, output_tokens: int = 5) -> None:
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens


class FakeBlock:
    def __init__(self, type_: str, text: str = "", thinking: str = "") -> None:
        self.type = type_
        self.text = text
        self.thinking = thinking


class FakeResponse:
    def __init__(self, content: list[FakeBlock], usage: FakeUsage | None = None) -> None:
        self.content = content
        self.usage = usage or FakeUsage()


class FakeStream:
    def __init__(self, chunks: list[str]) -> None:
        self._chunks = chunks

    def __enter__(self) -> "FakeStream":
        return self

    def __exit__(self, *exc_info: Any) -> None:
        return None

    @property
    def text_stream(self) -> Iterator[str]:
        return iter(self._chunks)


class FakeMessages:
    def __init__(
        self, responses: list[FakeResponse] | None = None, stream_chunks: list[str] | None = None
    ) -> None:
        self._responses = list(responses or [])
        self._stream_chunks = stream_chunks or []
        self.calls: list[dict[str, Any]] = []

    def create(self, **kwargs: Any) -> FakeResponse:
        # Snapshot at call time — real requests are serialized immediately,
        # so later in-place mutation of e.g. a `messages` history list must
        # not retroactively change what was recorded as sent.
        self.calls.append(copy.deepcopy(kwargs))
        return self._responses.pop(0)

    def stream(self, **kwargs: Any) -> FakeStream:
        self.calls.append(copy.deepcopy(kwargs))
        return FakeStream(self._stream_chunks)


class FakeClient:
    def __init__(
        self, responses: list[FakeResponse] | None = None, stream_chunks: list[str] | None = None
    ) -> None:
        self.messages = FakeMessages(responses, stream_chunks)
