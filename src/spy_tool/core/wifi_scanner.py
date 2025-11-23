import subprocess
import re



def _run_command(cmd: str) -> str:
    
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





def get_saved_profiles():

    output = _run_command("netsh wlan show profiles")
    if not output:
        return []

    # Lines like: "    All User Profile     : WiFiName"
    pattern = r"All User Profile\s*:\s*(.+)"
    profiles = re.findall(pattern, output)
    # Strip whitespace
    profiles = [p.strip() for p in profiles if p.strip()]
    return profiles





def get_profile_password(ssid: str) -> str:

    # Quote SSID in case it has spaces
    cmd = f'netsh wlan show profile name="{ssid}" key=clear'
    output = _run_command(cmd)
    if not output:
        return "<NO DATA>"

    # Line like: "    Key Content            : yourpassword"
    match = re.search(r"Key Content\s*:\s*(.+)", output)
    if match:
        return match.group(1).strip()

    return "<NO PASSWORD FOUND>"

def get_current_connected_ssid() -> str | None:
    """
    Returns the SSID of the currently connected WiFi, or None if not connected.
    Uses: netsh wlan show interfaces
    """
    output = _run_command("netsh wlan show interfaces")
    if not output:
        return None

    # خطی مثل: SSID                   : YourWifiName
    match = re.search(r"^\s*SSID\s*:\s*(.+)$", output, re.MULTILINE)
    if match:
        ssid = match.group(1).strip()
        # بعضی وقتا 'SSID' میشه 'SSID                   : ' خالی
        return ssid if ssid else None

    return None



def scan_wifi():

    profiles_names = get_saved_profiles()
    current = get_current_connected_ssid()

    result = {
        "current_ssid": current,
        "profiles": []
    }

    for ssid in profiles_names:
        password = get_profile_password(ssid)
        result["profiles"].append(
            {
                "ssid": ssid,
                "password": password,
                "is_current": (ssid == current),
            }
        )

    return result

