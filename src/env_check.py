# This is a tiny program that prints information about computer setup
import platform
import sys
from datetime import datetime

def main():
    print("Hello! This is my Day1 environment check.")

    now = datetime.now()
    print("Current time: {now}")

    print(f"Python version: {sys.version.split()[0]}")

    print(f"Operating system: {platform.system()}")
    print(f"OS version: {platform.version()}")

    print(f"Machine: {platform.machine()}")


    print("Setup looks good.")

if __name__ == "__main__":
    main()