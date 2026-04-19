import socket
import subprocess
import sys
from datetime import datetime

subprocess.call('clear', shell=True)

_scan_host = input('Hostname: ')
_scan_ip   = socket.gethostbyname(_scan_host)

t1 = datetime.now()

try:
    for port in range(1,1025):
        _sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if _sock.connect_ex((_scan_ip, port)):
            pass
        else:
            print(f'Port {port} is opening!')
        _sock.close()
except KeyboardInterrupt:
    print('[-] Stopped!')
    sys.exit()
except socket.error:
    print('[-] Could not connect to the host')
    sys.exit()

t2 = datetime.now()

print(f'Scan complete in {t2 - t1} second.')

