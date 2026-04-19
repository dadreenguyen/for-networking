#!/usr/bin/env python3


import subprocess
import sys


_host = input("Host: ")
_user = input("User: ")
# _pass = input("Pass: ")
_remote_cmd = "cat /etc/os-release"
_cmd = "ssh {}@{} '{}'".format(_user, _host, _remote_cmd)

ssh_exec = subprocess.Popen(
    _cmd,
    shell=True,
    stdout=subprocess.PIPE,
    universal_newlines=True
)

try:
    (output, error) = ssh_exec.communicate(timeout=5)
except subprocess.TimeoutExpired:
    print(f"[ERROR] Time out to connect to the host {_host}")
    ssh_exec.terminate() # Neu khong terminate thi process ssh van con chay ngam va se bao loi o terminal sau thoi gian SSH connect timeout
    sys.exit()
else:
    if ssh_exec.returncode == 0:
        print("[OUTPUT]")
        print(f"\t{output}")
    else:
        print(f"[ERROR] Coult not execute the remote command: ")
        print(f"\t{error}")
        ### Khong the print loi khi thuc thi remote command
