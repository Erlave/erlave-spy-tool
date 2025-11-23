from src.spy_tool.core.wifi_scanner import scan_wifi
from src.spy_tool.utils.save_output import save_output

import sys











def main():
    print("Erlave Spy Tool v1.0")
    print("Type 'run spy tool' to start.\n")

    command = input("> ").strip().lower()

    if command != "run spy tool":
        print("Unknown command. Try again.")
        sys.exit()

    print("\nStarting scan...\n")


    wifi_data = scan_wifi()
    # network_data = scan_current_network()
    # signal_data = scan_signal_strength()

    save_output(wifi_data)

    print("\nTask completed. Output saved.")


if __name__ == "__main__":
    main()
