import subprocess
import re


def _run(cmd: str) -> str:

    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        return result.stdout
    except Exception:
        return ""


def _map_quality(percent: int | None) -> str:

    if percent is None:
        return "Unknown"
    if percent >= 80:
        return "Excellent"
    if percent >= 60:
        return "Good"
    if percent >= 40:
        return "Medium"
    if percent > 0:
        return "Weak"
    return "Unknown"


def get_signal_strength() -> dict:

    output = _run("netsh wlan show interfaces")
    if not output:
        return {
            "connected": False,
            "ssid": None,
            "signal_percent": None,
            "quality": "Unknown",
        }

    # اگر هیچ اینترفیس وایرلسی نباشه، netsh ممکنه الکی یه متن خالی/بدردنخور بده
    # چک می‌کنیم اصلاً کلمه "State" و "SSID" وجود داره یا نه
    if "State" not in output and "SSID" not in output:
        return {
            "connected": False,
            "ssid": None,
            "signal_percent": None,
            "quality": "Unknown",
        }

    # SSID                   : MyWifi
    ssid = None
    m_ssid = re.search(r"^\s*SSID\s*:\s*(.+)$", output, re.MULTILINE)
    if m_ssid:
        raw_ssid = m_ssid.group(1).strip()
        if raw_ssid != "":
            ssid = raw_ssid

    # State                  : connected/disconnected
    connected = False
    m_state = re.search(r"^\s*State\s*:\s*(\w+)", output, re.MULTILINE)
    if m_state:
        state_val = m_state.group(1).strip().lower()
        if state_val == "connected":
            connected = True

    # Signal                 : 82%
    signal_percent = None
    m_signal = re.search(r"^\s*Signal\s*:\s*(\d+)\s*%", output, re.MULTILINE)
    if m_signal:
        try:
            signal_percent = int(m_signal.group(1))
        except ValueError:
            signal_percent = None

    quality = _map_quality(signal_percent)

    # اگر وصل نیست، منطقیه که سیگنال رو خالی بذاریم
    if not connected:
        return {
            "connected": False,
            "ssid": ssid,
            "signal_percent": None,
            "quality": "Unknown",
        }

    return {
        "connected": connected,
        "ssid": ssid,
        "signal_percent": signal_percent,
        "quality": quality,
    }
