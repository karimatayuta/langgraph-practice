"""ノード共通ユーティリティ."""

import re
from typing import TypeVar, overload

import litellm
from bs4 import BeautifulSoup
from pydantic import BaseModel

from src.config import get_settings

T = TypeVar("T", bound=BaseModel)


def get_text_content(html: str, max_length: int = 8000) -> str:
    """HTML からテキストコンテンツを抽出（LLM 用に短縮）."""
    soup = BeautifulSoup(html, "html.parser")

    # script, style を除去
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator="\n", strip=True)
    # 連続する空行を削除
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text[:max_length]


@overload
def call_llm(prompt: str) -> str: ...


@overload
def call_llm(prompt: str, response_model: type[T]) -> T: ...


def call_llm(prompt: str, response_model: type[T] | None = None) -> str | T:
    """LLM を呼び出してレスポンスを取得.

    Args:
        prompt: LLMに送るプロンプト
        response_model: Pydanticモデル（指定時はStructured Outputを使用）

    Returns:
        response_modelが指定されていない場合: str
        response_modelが指定されている場合: そのモデルのインスタンス
    """
    settings = get_settings()

    kwargs: dict = {
        "model": settings.llm_model,
        "api_base": settings.llm_api_base,
        "api_key": settings.llm_api_key,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "stream": False,
    }

    if response_model is not None:
        # Pass an explicit schema dict to avoid provider adapters mutating
        # required fields (which can cause local-model stalls).
        kwargs["response_format"] = {
            "type": "json_schema",
            "json_schema": {
                "name": response_model.__name__,
                "strict": True,
                "schema": response_model.model_json_schema(),
            },
        }

    response = litellm.completion(**kwargs)
    content = response.choices[0].message.content or ""

    if response_model is not None:
        return response_model.model_validate_json(content)

    return content
