import subprocess
import platform
import socket
import getpass
from datetime import datetime
import re
import requests


# -------- helpers --------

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


# -------- system info --------

def get_system_info() -> dict:

    return {
        "hostname": socket.gethostname(),
        "username": getpass.getuser(),
        "os": f"{platform.system()} {platform.release()}",
        "arch": platform.machine(),
        "report_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


# -------- adapters info --------

def get_adapters_info() -> list[dict]:

    output = _run("netsh interface show interface")
    adapters: list[dict] = []
    if not output:
        return adapters

    lines = output.splitlines()

    header_found = False
    for line in lines:
        if "Admin State" in line and "Interface Name" in line:
            header_found = True
            continue
        if not header_found:
            continue

        parts = line.split()
        if len(parts) < 4:
            continue

        admin_state = parts[0]
        state = parts[1]
        iface_type = parts[2]
        name = " ".join(parts[3:])

        # rough type detection using name
        lower_name = name.lower()
        if "wi-fi" in lower_name or "wifi" in lower_name or "wireless" in lower_name:
            t = "Wireless"
        elif "ethernet" in lower_name:
            t = "Ethernet"
        elif any(x in lower_name for x in ["vpn", "tap", "tun", "wireguard", "openvpn"]):
            t = "Virtual"
        else:
            t = "Unknown"

        adapters.append(
            {
                "name": name,
                "description": name,
                "status": "Up" if state.lower() == "connected" else state,
                "type": t,
            }
        )
    return adapters


# -------- connection type / vpn detection --------

def detect_connection_type(adapters_info: list[dict]) -> dict:

    conn_type = "None"
    adapter_name = None
    possible_vpn = False

    for ad in adapters_info:
        status = (ad.get("status") or "").lower()
        if status in ("up", "connected"):
            t = ad.get("type", "")
            name = ad.get("name", "")
            if t == "Wireless" and conn_type == "None":
                conn_type = "WiFi"
                adapter_name = name
            elif t == "Ethernet" and conn_type in ("None", "WiFi"):
                # prefer Ethernet over WiFi if active
                conn_type = "Ethernet"
                adapter_name = name

        # vpn detect (simple heuristic)
        name_lower = (ad.get("name") or "").lower()
        if any(x in name_lower for x in ["vpn", "tap", "tun", "wireguard", "openvpn"]):
            possible_vpn = True

    return {
        "type": conn_type,
        "adapter_name": adapter_name,
        "possible_vpn": possible_vpn,
    }


# -------- local network info (ipconfig) --------

def get_local_network_info() -> dict:

    output = _run("ipconfig /all")
    if not output:
        return {
            "ipv4": None,
            "subnet_mask": None,
            "gateway": None,
            "dns_servers": [],
            "mac_address": None,
        }

    ipv4 = None
    subnet = None
    gateway = None
    dns_servers: list[str] = []
    mac = None

    # IPv4 Address. . . . . . . . . . . : 192.168.1.10(Preferred)
    m = re.search(r"IPv4 Address[^\:]*:\s*([0-9\.]+)", output)
    if m:
        ipv4 = m.group(1).strip()

    # Subnet Mask . . . . . . . . . . . : 255.255.255.0
    m = re.search(r"Subnet Mask[^\:]*:\s*([0-9\.]+)", output)
    if m:
        subnet = m.group(1).strip()

    # Default Gateway . . . . . . . . . : 192.168.1.1
    m = re.search(r"Default Gateway[^\:]*:\s*([0-9\.]+)", output)
    if m:
        gateway = m.group(1).strip()

    # DNS Servers . . . . . . . . . . . : 8.8.8.8
    #                                    1.1.1.1
    dns_block = re.search(r"DNS Servers[^\:]*:\s*([0-9\.\s\r\n]+)", output)
    if dns_block:
        block = dns_block.group(1)
        for line in block.splitlines():
            line = line.strip()
            if re.match(r"^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$", line):
                dns_servers.append(line)

    # Physical Address. . . . . . . . . : AA-BB-CC-DD-EE-FF
    mac_match = re.search(
        r"Physical Address[^\:]*:\s*([0-9A-Fa-f]{2}(?:-[0-9A-Fa-f]{2}){5})",
        output
    )
    if mac_match:
        mac = mac_match.group(1).strip()

    return {
        "ipv4": ipv4,
        "subnet_mask": subnet,
        "gateway": gateway,
        "dns_servers": dns_servers,
        "mac_address": mac,
    }


# -------- public ip (placeholder, بدون اینترنت اینجا) --------

def get_public_ip(timeout: float = 3.0) -> dict:

    try:
        # سرویس‌های ساده: api.ipify.org, ifconfig.me, ipinfo.io/ip ...
        resp = requests.get("https://api.ipify.org", timeout=timeout)
        if resp.status_code == 200:
            ip = resp.text.strip()
            return {
                "ip": ip if ip else None,
                "reachable": True,
            }
        else:
            return {
                "ip": None,
                "reachable": False,
            }
    except Exception:
        return {
            "ip": None,
            "reachable": False,
        }



# -------- connectivity test (ping) --------

def run_connectivity_test(target: str = "8.8.8.8", count: int = 3) -> dict:

    cmd = f"ping {target} -n {count}"
    output = _run(cmd)
    status = "FAILED"
    avg_ms = None

    if "TTL=" in output:
        status = "OK"
        # Average = 32ms
        m = re.search(r"Average = (\d+)ms", output)
        if m:
            avg_ms = float(m.group(1))

    return {
        "target": target,
        "status": status,
        "avg_latency_ms": avg_ms,
    }


# -------- high-level aggregator --------

def get_network_info() -> dict:

    system = get_system_info()
    adapters = get_adapters_info()
    connection = detect_connection_type(adapters)
    local = get_local_network_info()
    public = get_public_ip()
    connectivity = run_connectivity_test()

    return {
        "system": system,
        "adapters": adapters,
        "connection": connection,
        "local": local,
        "public": public,
        "connectivity_test": connectivity,
    }
