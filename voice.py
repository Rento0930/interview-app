import subprocess
import os

def record_and_transcribe():
    """PowerShell経由でWindowsのマイクを使って音声認識する"""
    
    ps_script = """
Add-Type -AssemblyName System.Speech
$recognizer = New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo("ja-JP"))
$recognizer.SetInputToDefaultAudioDevice()
$grammar = New-Object System.Speech.Recognition.DictationGrammar
$recognizer.LoadGrammar($grammar)
$recognizer.BabbleTimeout = [TimeSpan]::FromSeconds(3)
$recognizer.InitialSilenceTimeout = [TimeSpan]::FromSeconds(5)
$result = $recognizer.Recognize()
if ($result) {
    Write-Output $result.Text
}
$recognizer.Dispose()
"""
    
    # WindowsのTEMPフォルダにps1ファイルを保存
    win_temp = subprocess.run(
        ["powershell.exe", "-Command", "echo $env:TEMP"],
        capture_output=True
    ).stdout.decode('cp932', errors='ignore').strip()
    
    ps_path = win_temp + "\\interview_voice.ps1"
    
    with open(ps_path, 'w', encoding='utf-8') as f:
        f.write(ps_script)

    try:
        print("🎤 話しかけてください...")
        result = subprocess.run(
            ["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", ps_path],
            capture_output=True, timeout=15
        )
        raw = result.stdout.decode('cp932', errors='ignore')
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
        skip_words = ["Windows PowerShell", "Copyright", "Microsoft", "https://", "インストール"]
        text = ""
        for line in lines:
            if not any(word in line for word in skip_words):
                text = line
                break
        return text if text else "（音声を認識できませんでした）"
    finally:
        try:
            os.remove(ps_path)
        except:
            pass

# 動作テスト
if __name__ == "__main__":
    print("音声認識テスト開始")
    result = record_and_transcribe()
    print(f"認識結果：{result}")