# 📄 **README.md**

````markdown
# erlave-spy-tool

A Windows-only CLI tool for personal network analysis and monitoring.

## Features

- List all saved WiFi profiles on your system
- Display WiFi passwords (system-owned only)
- Show the currently connected WiFi
- Detect WiFi signal strength
- Display system IP, Gateway, DNS, and MAC address
- Optionally fetch Public IP
- Save output to a text file (`erlave-report.txt`) in the same folder as the executable (works on USB drive)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/erlave-spy-tool.git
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

## File Structure

```
erlave-spy-tool/
├── src/
│   └── spy-tool/
│       ├── config.py
│       ├── core/
│       └── utils/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```