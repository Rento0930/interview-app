import tkinter as tk
from tkinter import scrolledtext
import threading
from ai_engine import generate_question, evaluate_answer
from voice import record_and_transcribe

class InterviewApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI面接練習アプリ")
        self.root.geometry("700x600")
        self.root.configure(bg="#1e1e2e")
        
        self.question = ""
        self.question_num = 1
        self.job_type = "エンジニア"
        
        self.build_ui()
    
    def build_ui(self):
        # タイトル
        tk.Label(self.root, text="AI面接練習", font=("Arial", 20, "bold"),
                 bg="#1e1e2e", fg="#cdd6f4").pack(pady=10)
        
        # 職種選択
        frame_job = tk.Frame(self.root, bg="#1e1e2e")
        frame_job.pack()
        tk.Label(frame_job, text="職種：", bg="#1e1e2e", fg="#cdd6f4").pack(side=tk.LEFT)
        self.job_var = tk.StringVar(value="総合職（新卒）")
        job_menu = tk.OptionMenu(frame_job, self.job_var,
                          "総合職（新卒）", "技術職（新卒）",
                          "ソフトウェアエンジニア", "インフラエンジニア", "データサイエンティスト",
                          "営業", "マーケティング", "企画", "人事", "経理",
                          "UIUXデザイナー", "グラフィックデザイナー",
                          "コンサルタント", "研究職", "医療・福祉")
        job_menu.pack(side=tk.LEFT)
        
        # 質問表示
        tk.Label(self.root, text="面接官の質問：", font=("Arial", 12),
                 bg="#1e1e2e", fg="#89b4fa").pack(anchor="w", padx=20, pady=(15,0))
        self.question_box = tk.Text(self.root, height=4, width=70,
                                     bg="#313244", fg="#cdd6f4",
                                     font=("Arial", 11), wrap=tk.WORD)
        self.question_box.pack(padx=20)
        self.question_box.insert("1.0", "「質問を生成」ボタンを押してください")
        self.question_box.config(state=tk.DISABLED)
        
        # ボタン行
        frame_btn = tk.Frame(self.root, bg="#1e1e2e")
        frame_btn.pack(pady=10)
        tk.Button(frame_btn, text="質問を生成", command=self.generate,
                  bg="#89b4fa", fg="#1e1e2e", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="🎤 音声入力", command=self.record,
                  bg="#a6e3a1", fg="#1e1e2e", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="⌨️ 文字入力", command=self.text_input,
                  bg="#cba6f7", fg="#1e1e2e", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="回答を評価", command=self.evaluate,
                  bg="#f38ba8", fg="#1e1e2e", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)
        
        # 回答表示
        tk.Label(self.root, text="あなたの回答：", font=("Arial", 12),
                 bg="#1e1e2e", fg="#89b4fa").pack(anchor="w", padx=20)
        self.answer_box = scrolledtext.ScrolledText(self.root, height=5, width=70,
                                                     bg="#313244", fg="#cdd6f4",
                                                     font=("Arial", 11), wrap=tk.WORD)
        self.answer_box.pack(padx=20)
        
        # フィードバック
        tk.Label(self.root, text="AIフィードバック：", font=("Arial", 12),
                 bg="#1e1e2e", fg="#89b4fa").pack(anchor="w", padx=20, pady=(10,0))
        self.feedback_box = scrolledtext.ScrolledText(self.root, height=6, width=70,
                                                       bg="#313244", fg="#a6e3a1",
                                                       font=("Arial", 11), wrap=tk.WORD)
        self.feedback_box.pack(padx=20)
        
        # ステータス
        self.status_var = tk.StringVar(value="準備完了")
        tk.Label(self.root, textvariable=self.status_var,
                 bg="#1e1e2e", fg="#fab387").pack(pady=5)
    
    def generate(self):
        self.status_var.set("質問を生成中...")
        self.root.update()
        self.job_type = self.job_var.get()
        self.question = generate_question(self.job_type, self.question_num)
        self.question_box.config(state=tk.NORMAL)
        self.question_box.delete("1.0", tk.END)
        self.question_box.insert("1.0", self.question)
        self.question_box.config(state=tk.DISABLED)
        self.question_num += 1
        self.status_var.set("質問を生成しました。回答してください。")
    
    def record(self):
        self.status_var.set("🎤 話しかけてください...")
        self.root.update()
        def run():
            text = record_and_transcribe()
            self.answer_box.delete("1.0", tk.END)
            self.answer_box.insert("1.0", text)
            self.status_var.set("音声認識完了！")
        threading.Thread(target=run, daemon=True).start()
    
    def text_input(self):
        popup = tk.Toplevel(self.root)
        popup.title("回答を入力")
        popup.geometry("500x300")
        popup.configure(bg="#1e1e2e")
        popup.focus_force()
        
        tk.Label(popup, text="回答を入力してください：",
                 bg="#1e1e2e", fg="#cdd6f4", font=("Arial", 11)).pack(pady=10)
        
        text_area = scrolledtext.ScrolledText(popup, height=8, width=55,
                                               bg="#313244", fg="#cdd6f4",
                                               font=("Arial", 11), wrap=tk.WORD)
        text_area.pack(padx=10)
        text_area.focus_set()
        
        def confirm():
            text = text_area.get("1.0", tk.END).strip()
            self.answer_box.delete("1.0", tk.END)
            self.answer_box.insert("1.0", text)
            popup.destroy()
            self.status_var.set("入力完了！")
        
        tk.Button(popup, text="確定", command=confirm,
                  bg="#89b4fa", fg="#1e1e2e", font=("Arial", 11, "bold"),
                  width=10).pack(pady=10)
    
    def evaluate(self):
        answer = self.answer_box.get("1.0", tk.END).strip()
        if not answer:
            self.status_var.set("回答を入力してください")
            return
        self.status_var.set("評価中...")
        self.root.update()
        def run():
            feedback = evaluate_answer(self.question, answer)
            self.feedback_box.config(state=tk.NORMAL)
            self.feedback_box.delete("1.0", tk.END)
            self.feedback_box.insert("1.0", feedback)
            self.status_var.set("評価完了！")
        threading.Thread(target=run, daemon=True).start()