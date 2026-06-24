from groq import Groq
from dotenv import load_dotenv
import os   

load_dotenv()  # .envファイルから環境変数を読み込む

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_question(job_type, question_number):
    """面接質問を生成する"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "あなたは採用面接官です。日本語で面接質問を1つだけ生成してください。質問文のみ返してください。"
            },
            {
                "role": "user",
                "content": f"{job_type}の面接、{question_number}問目の質問をしてください。"
            }
        ]
    )
    return response.choices[0].message.content

def evaluate_answer(question, answer):
    """回答を評価してフィードバックを返す"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
"content": "あなたは新卒採用の面接官です。学生の回答を評価し、日本語でフィードバックをしてください。"
            },
            {
                "role": "user",
                "content": f"質問：{question}\n回答：{answer}"
            }
        ]
    )
    return response.choices[0].message.content

# 動作テスト
if __name__ == "__main__":
    print("質問を生成中...")
    question = generate_question("エンジニア", 1)
    print(f"質問：{question}")