import os
from datetime import datetime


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
                f.write("\n\n=== Current Network Info ===\n")
                f.write(str(network_data))



            # ---- Signal Strength ----
            if signal_data is not None:
                f.write("\n\n=== Signal Strength ===\n")
                f.write(str(signal_data))

                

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
