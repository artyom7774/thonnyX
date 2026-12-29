import subprocess
import threading


def run():
    thr = threading.Thread(target=lambda: subprocess.run(
        ["python/python.exe", "start.py"],
        capture_output=True,
        text=True,
        creationflags=subprocess.CREATE_NO_WINDOW
    ))

    thr.start()


if __name__ == "__main__":
    run()
