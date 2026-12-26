"""Aspetta che la home risponda, per un massimo di secondi: python controlla.py 60"""
import sys
import time
from urllib.request import ProxyHandler, build_opener

fine = time.monotonic() + float(sys.argv[1])
while True:
    try:
        with build_opener(ProxyHandler({})).open("http://127.0.0.1:8060/", timeout=5) as risposta:
            if b"Benvenuti a casa" in risposta.read():
                sys.exit(0)
    except OSError:
        pass
    if time.monotonic() >= fine:
        sys.exit(1)
    time.sleep(1)
