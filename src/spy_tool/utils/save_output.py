import os
from datetime import datetime


def format_network_section(network_data: dict) -> str:
    lines = []
    
    system = network_data.get("system", {})
    conn = network_data.get("connection", {})
    local = network_data.get("local", {})
    public = network_data.get("public", {})
    adapters = network_data.get("adapters", [])
    connectivity = network_data.get("connectivity_test", {})

    # --- System Info ---
    lines.append("=== System Info ===")
    lines.append(f"Hostname   : {system.get('hostname', 'N/A')}")
    lines.append(f"Username   : {system.get('username', 'N/A')}")
    lines.append(f"OS         : {system.get('os', 'N/A')}")
    lines.append(f"Arch       : {system.get('arch', 'N/A')}")
    lines.append(f"Report Time: {system.get('report_time', 'N/A')}")
    lines.append("")

    # --- Connection Info ---
    lines.append("=== Connection Info ===")
    lines.append(f"Type        : {conn.get('type', 'N/A')}")
    lines.append(f"Adapter     : {conn.get('adapter_name', 'N/A')}")
    lines.append(f"Possible VPN: {'Yes' if conn.get('possible_vpn') else 'No'}")
    lines.append("")

    # --- Local Network Info ---
    lines.append("=== Local Network Info ===")
    lines.append(f"IPv4         : {local.get('ipv4', 'N/A')}")
    lines.append(f"Subnet Mask  : {local.get('subnet_mask', 'N/A')}")
    lines.append(f"Gateway      : {local.get('gateway', 'N/A')}")
    dns_servers = local.get("dns_servers", [])
    if dns_servers:
        lines.append("DNS Servers  :")
        for dns in dns_servers:
            lines.append(f"  - {dns}")
    else:
        lines.append("DNS Servers  : N/A")
    lines.append(f"MAC Address  : {local.get('mac_address', 'N/A')}")
    lines.append("")

    # --- Public IP ---
    lines.append("=== Public IP ===")
    lines.append(f"IP        : {public.get('ip', 'N/A')}")
    lines.append(f"Reachable : {'Yes' if public.get('reachable') else 'No'}")
    lines.append("")

    # --- Connectivity Test ---
    lines.append("=== Connectivity Test ===")
    lines.append(f"Target     : {connectivity.get('target', 'N/A')}")
    lines.append(f"Status     : {connectivity.get('status', 'N/A')}")
    avg = connectivity.get("avg_latency_ms")
    lines.append(f"Avg Latency: {avg} ms" if avg is not None else "Avg Latency: N/A")
    lines.append("")

    # --- Adapters ---
    lines.append("=== Network Adapters ===")
    if not adapters:
        lines.append("No adapters data.")
    else:
        for idx, ad in enumerate(adapters, start=1):
            lines.append(f"[{idx}] Name       : {ad.get('name', 'N/A')}")
            lines.append(f"     Type       : {ad.get('type', 'N/A')}")
            lines.append(f"     Status     : {ad.get('status', 'N/A')}")
            lines.append(f"     Description: {ad.get('description', 'N/A')}")
            lines.append("")
    
    return "\n".join(lines)


def format_signal_section(signal_data: dict) -> str:
    lines = []
    lines.append("=== WiFi Signal ===")

    if not signal_data:
        lines.append("No signal data.")
        return "\n".join(lines)

    connected = signal_data.get("connected", False)
    ssid = signal_data.get("ssid", "N/A")
    percent = signal_data.get("signal_percent")
    quality = signal_data.get("quality", "Unknown")

    lines.append(f"Connected : {'Yes' if connected else 'No'}")
    lines.append(f"SSID      : {ssid}")
    lines.append(
        f"Signal    : {percent}% ({quality})"
        if percent is not None
        else f"Signal    : N/A ({quality})"
    )

    return "\n".join(lines)


def save_output(wifi_data=None, network_data=None, signal_data=None):
    # TODO: replace with real function from utils/save_output.py
    try:
        with open("spy_output.txt", "w", encoding="utf-8") as f:

            # ---- Saved WiFi Networks ----
            f.write("=== Saved WiFi Networks ===\n\n")
            profiles = wifi_data.get("profiles", [])
            current_ssid = wifi_data.get("current_ssid")

            if not profiles:
                f.write("No saved WiFi profiles found.\n\n")
            else:
                for idx, item in enumerate(profiles, start=1):
                    ssid = item.get("ssid", "<UNKNOWN SSID>")
                    password = item.get("password", "<NO PASSWORD>")
                    is_current = item.get("is_current", False)

                    marker = " (CONNECTED)" if is_current else ""
                    f.write(f"[{idx}] SSID    : {ssid}{marker}\n")
                    f.write(f"    Password: {password}\n\n")



            # ---- Current Network Info ----
            if network_data is not None:
                
                f.write(str((format_network_section(network_data))))
                f.write("\n")



            # ---- Signal Strength ----
            if signal_data is not None:
                f.write(format_signal_section(signal_data))
                f.write("\n")



        print("[✔] Output saved to spy_output.txt")
    except Exception as e:
        print(f"[ERROR] Failed to save output: {e}")


# def save_output(data, file_path):

#     try:
#         lines = []
#         lines.append("==== ERLAVE SPY TOOL - WIFI REPORT ====\n")
#         lines.append(f"Generated at: {datetime.now()}\n\n")

#         for item in data:
#             current = " (CONNECTED)" if item.get("current") else ""
#             lines.append(f"SSID: {item.get('name')}{current}")
#             lines.append(f"Password: {item.get('password')}\n")

#         os.makedirs(os.path.dirname(file_path), exist_ok=True)

#         with open(file_path, "w", encoding="utf-8") as f:
#             f.write("\n".join(lines))

#         return True

#     except Exception as e:
#         print("Error saving output:", e)
#         return False
