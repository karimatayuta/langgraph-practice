"""LLM プロンプト定義."""

CLASSIFY_PAGE_PROMPT = """
以下の HTML コンテンツを分析し、このページが FAQ（よくある質問）ページかどうか判定してください。

HTML:
{html_content}

FAQ ページの特徴:
- 質問と回答のペアが複数ある
- "FAQ", "よくある質問", "Q&A" などのキーワードがある
- アコーディオン形式や Q: A: 形式の構造がある

回答は JSON 形式で:
{{"is_faq": true}} または {{"is_faq": false}}

JSON のみを出力してください。
"""

EXTRACT_FAQ_PROMPT = """
以下の HTML コンテンツから FAQ（質問と回答のペア）を抽出してください。

HTML:
{html_content}

以下の JSON 形式で出力してください:
{{
  "faqs": [
    {{"question": "質問文", "answer": "回答文"}},
    ...
  ]
}}

注意:
- 質問と回答のペアのみを抽出
- HTML タグは除去して、テキストのみを抽出
- 質問と回答が明確に対応しているもののみ抽出

JSON のみを出力してください。
"""
