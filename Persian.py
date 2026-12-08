import subprocess
import sys

def ensure_packages():
    required = {
        "arabic_reshaper": "arabic-reshaper",
        "bidi": "python-bidi",
    }
    missing = []
    for module_name, pip_name in required.items():
        try:
            __import__(module_name)
        except ImportError:
            missing.append(pip_name)

    if missing:
        print("[*] Installing:", " ".join(missing))
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", *missing])
        except subprocess.CalledProcessError:
            print("[!] Auto-install failed. Run manually:")
            print("    pip install", " ".join(missing))
            sys.exit(1)
        print("[+] Installation complete.\n")

ensure_packages()

from arabic_reshaper import reshape
from bidi.algorithm import get_display

def fix_text(text):
    return get_display(reshape(text))

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(fix_text(" ".join(sys.argv[1:])))
    elif not sys.stdin.isatty():
        for line in sys.stdin:
            line = line.rstrip("\n")
            if line:
                print(fix_text(line))
    else:
        print("Enter text (Ctrl+C to exit):")
        try:
            while True:
                line = input("> ")
                if line:
                    print(fix_text(line))
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
