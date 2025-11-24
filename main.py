from src.spy_tool.core.wifi_scanner import scan_wifi
from src.spy_tool.utils.save_output import save_output
from src.spy_tool.core.network_info import get_network_info
from src.spy_tool.core.signal_strength import get_signal_strength

import sys











def main():
    print("Erlave Spy Tool v1.0")
    print("Type 'run spy tool' or '1' to start.\n")

    command = input("> ").strip().lower()

    if command != "1" and command != "run spy tool":
        print("Unknown command. Try again.")
        sys.exit()

    print("\nStarting scan...\n")


    wifi_data = scan_wifi()
    network_data = get_network_info()
    signal_data = get_signal_strength()

    save_output(wifi_data,network_data,signal_data)

    print("\nTask completed. Output saved.")


if __name__ == "__main__":
    main()
