"""Tests for faq_crawler nodes."""

import pytest
from pydantic import BaseModel

from src.faq_crawler.nodes._utils import call_llm
from src.faq_crawler.nodes.classify_page import execute as classify_page_execute
from src.faq_crawler.nodes.extract_faq import execute as extract_faq_execute
from src.faq_crawler.schemas import FAQItem
from src.faq_crawler.state import CrawlState


class _FakeMessage:
    """Minimal fake message object for litellm response."""

    def __init__(self, content: str):
        self.content = content


class _FakeChoice:
    """Minimal fake choice object for litellm response."""

    def __init__(self, content: str):
        self.message = _FakeMessage(content)


class _FakeCompletionResponse:
    """Minimal fake completion response with choices."""

    def __init__(self, content: str):
        self.choices = [_FakeChoice(content)]


class _SchemaProbeResponse(BaseModel):
    """Structured output schema probe model."""

    question: str
    answer: str
    source_url: str = ""


class TestCallLLM:
    """Tests for call_llm function."""

    def test_call_llm_returns_string(self):
        """LLM 呼び出しが文字列を返すことを確認."""
        result = call_llm("これはテストです。")

        assert isinstance(result, str)
        assert len(result) > 0

    def test_call_llm_responds_to_prompt(self):
        """LLM がプロンプトに応答することを確認."""
        result = call_llm("What is 1 + 1? Reply with only the number.")

        assert "2" in result


class SimpleResponse(BaseModel):
    """テスト用シンプルレスポンスモデル."""

    answer: int


class TestCallLLMStructured:
    """Tests for call_llm with structured output."""

    def test_call_llm_with_response_model_returns_pydantic_instance(self):
        """response_model 指定時に Pydantic インスタンスが返ることを確認."""
        result = call_llm(
            "What is 1 + 1? Return only the number.",
            response_model=SimpleResponse,
        )

        assert isinstance(result, SimpleResponse)
        assert result.answer == 2

    def test_call_llm_structured_sends_explicit_json_schema(self, monkeypatch):
        """response_format に明示的な json_schema を渡すことを確認."""
        captured_kwargs = {}

        class DummySettings:
            llm_model = "dummy-model"
            llm_api_base = "http://dummy.local/v1"
            llm_api_key = "dummy-key"

        def fake_completion(**kwargs):
            captured_kwargs.update(kwargs)
            return _FakeCompletionResponse(
                '{"question":"Q","answer":"A","source_url":""}',
            )

        monkeypatch.setattr(
            "src.faq_crawler.nodes._utils.get_settings",
            lambda: DummySettings(),
        )
        monkeypatch.setattr(
            "src.faq_crawler.nodes._utils.litellm.completion",
            fake_completion,
        )

        result = call_llm("schema probe", response_model=_SchemaProbeResponse)

        assert isinstance(result, _SchemaProbeResponse)
        assert result.source_url == ""
        assert isinstance(captured_kwargs["response_format"], dict)
        assert captured_kwargs["response_format"]["type"] == "json_schema"
        assert (
            captured_kwargs["response_format"]["json_schema"]["schema"]
            == _SchemaProbeResponse.model_json_schema()
        )


class TestClassifyPage:
    """Tests for classify_page node."""

    def test_classify_page_returns_is_faq_true_for_faq_content(self):
        """FAQコンテンツに対してis_faq_page=Trueを返すことを確認."""
        state = CrawlState(
            start_url="https://example.com",
            current_url="https://example.com/faq",
            current_html="""
            <html>
            <body>
                <h1>よくある質問 (FAQ)</h1>
                <div>
                    <p>Q: このサービスは何ですか？</p>
                    <p>A: これはテスト用のサービスです。</p>
                </div>
                <div>
                    <p>Q: 料金はいくらですか？</p>
                    <p>A: 無料でご利用いただけます。</p>
                </div>
            </body>
            </html>
            """,
        )

        result = classify_page_execute(state)

        assert result["is_faq_page"] is True


class TestExtractFAQ:
    """Tests for extract_faq node."""

    def test_extract_faq_returns_faq_items(self):
        """FAQページからFAQアイテムを抽出できることを確認."""
        state = CrawlState(
            start_url="https://example.com",
            current_url="https://example.com/faq",
            current_html="""
            <html>
            <body>
                <h1>よくある質問 (FAQ)</h1>
                <div>
                    <p>Q: このサービスは何ですか？</p>
                    <p>A: これはテスト用のサービスです。</p>
                </div>
            </body>
            </html>
            """,
            is_faq_page=True,
        )

        result = extract_faq_execute(state)

        assert "faqs" in result
        assert len(result["faqs"]) > 0
        assert all(isinstance(faq, FAQItem) for faq in result["faqs"])
