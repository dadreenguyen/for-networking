#!/usr/bin/env python3


import subprocess
import sys
import pexpect
import getpass
import tempfile

fname = tempfile.mktemp()
fout = open(fname, 'wb')

_host = input("Host: ")
_user = input("User: ")
# _pass = input('Pass: ')
_pass = getpass.getpass('Pass: ')


_options = '-q -oStrictHostKeyChecking=no -oUserKnownHostsFile=/dev/null -oPubkeyAuthentication=no'
_remote_cmd = "cat /etc/os-reasdflease"
_cmd = "ssh {}@{} {} '{}'".format(_user, _host, _options, _remote_cmd)

child = pexpect.spawn(_cmd, timeout=5)
child.expect(['password: '])
child.sendline(_pass)
child.logfile = fout
child.expect(pexpect.EOF)
child.close()


fin = open(fname, 'rb')
stdout = fin.read()
fin.close()

if 0 != child.exitstatus:
    print(f"[ERROR] {stdout.decode('utf-8')}")
    # raise Exception(stdout.decode('utf-8'))
else:
    print(f"[OUTPUT] {stdout.decode('utf-8')}")