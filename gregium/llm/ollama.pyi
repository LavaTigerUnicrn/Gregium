"""
A ChatBot using Ollama

Use .hf for HuggingFace version
"""

from collections.abc import Iterator, Sequence
from typing import Any

import ollama

from . import ChatBot, Role

class OllamaChatBot(ChatBot):
    """
    A ChatBot using Ollama

    :param model: The model name
    :type model: str
    """

    model: str
    "The model name"
    message_history: list[dict[str, Any] | ollama.Message]
    "The message history, can contain Ollama messages or normal dictionaries (same format)"

    def __init__(self,model:str): ...

    def flush(self) -> ollama.Message: ...

    def flush_stream(self) -> Iterator[ollama.Message]: ...

    def chat(self, prompt: str, role: Role = "user", thinking:str|None=None,images:Sequence[ollama.Image]|None=None) -> str: ...

    def chat_raw(self, prompt: str, role: Role = "user", thinking:str|None=None,images:Sequence[ollama.Image]|None=None) -> dict: ...

    def chat_stream(self, prompt: str, role: Role = "user", thinking:str|None=None,images:Sequence[ollama.Image]|None=None) -> Iterator[str]: ...

    def chat_stream_raw(self, prompt: str, role: Role = "user", thinking:str|None=None,images:Sequence[ollama.Image]|None=None) -> Iterator[dict]: ...