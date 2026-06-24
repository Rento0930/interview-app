# AI面接練習アプリ

AIを活用した面接練習アプリです。面接官役のAIが質問を生成し、あなたの回答を評価・フィードバックします。

## 機能
- 職種別の面接質問を自動生成
- 音声入力 / テキスト入力で回答
- AIによる回答評価とフィードバック

## 使用技術
- Python
- tkinter（GUI）
- Groq API（LLM）
- PowerShell（音声認識）

## セットアップ

### 1. 必要なライブラリをインストール
pip install groq python-dotenv

### 2. .envファイルを作成
GROQ_API_KEY=your_api_key_here

### 3. 起動
python main.py

## 注意事項
- Groq APIキーが必要です（https://console.groq.com）
- 音声入力はWindows限定です
