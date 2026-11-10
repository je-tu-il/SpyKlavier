# -*- coding: utf-8 -*-
"""SpyKlavier - Keyboard Telemetry & WPM Analytics Engine"""
def analyze_typing_session(keystrokes, session_duration_sec):
    total_chars = len(keystrokes)
    wpm = (total_chars / 5.0) / max(0.1, (session_duration_sec / 60.0))
    errors = sum(1 for k in keystrokes if k.get("is_backspace"))
    accuracy = max(0.0, 100.0 - (errors / max(1, total_chars) * 100.0))
    return {
        "wpm": round(wpm, 1),
        "accuracy": round(accuracy, 1),
        "total_keystrokes": total_chars,
        "errors_count": errors
    }
