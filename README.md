# 📄 **README.md**


# erlave-spy-tool

A Windows-only CLI tool for personal network analysis and monitoring.

## Features

- List all saved WiFi profiles on your system
- Display WiFi passwords (system-owned only)
- Show the currently connected WiFi
- Detect WiFi signal strength
- Display system IP, Gateway, DNS, and MAC address
- Optionally fetch Public IP
- Save output to a text file (`spy_output.txt`) in the same folder as the executable (works on USB drive)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Erlave/erlave-spy-tool.git
````

2. Navigate to the project folder:

```bash
cd erlave-spy-tool
```

3. Install required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the tool:

```bash
python main.py
```

Or build an executable for portable use:

```bash
pyinstaller --onefile main.py
```

Then run `main.exe` from any folder or USB drive.
---

### 🔽 Download EXE (Windows)

You can download the ready-to-use Windows executable (no Python required) from:

👉 **Download:** `click_now.exe`
[https://erlave.ir/Spy-tool/click_now.exe](https://erlave.ir/Spy-tool/click_now.exe)

#### Run

1. Download `click_now.exe` from the link above.

2. Save it somewhere like `Desktop` or a tools folder.

3. Double–click `click_now.exe` to open it.

4. In the console, type:

   ```text
   run spy tool
   ```
    or
   ```text
   1
   ```
  
5. Wait for the scan to complete.

6. A file named:

   ```text
   spy_output.txt
   ```

   will be created **in the same folder as `click_now.exe`**.

You can open `spy_output.txt` with any text editor to see:

* System info
* Network & adapter info
* Local IP, DNS, MAC
* Public IP
* Saved WiFi networks + passwords
* Current WiFi signal strength


## File Structure

```
erlave-spy-tool/
│
├── src/
│   └── spy-tool/
│       ├── __init__.py
│       │
│       ├── config.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── wifi_scanner.py
│       │   ├── network_info.py
│       │   ├── signal_strength.py
│       │
│       └── utils/
│           ├── __init__.py
│           ├── save_output.py
│           
├── main.py
│
├── requirements.txt
├── README.md
└── .gitignore

```
