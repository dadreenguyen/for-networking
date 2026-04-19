#!/usr/bin/env python3

import paramiko
import subprocess
import getpass


_host = input("Host: ")
_user = input("User: ")
# _pass = input('Pass: ')
_pass = getpass.getpass('Pass: ')


ssh_client = paramiko.SSHClient()
ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh_client.connect(
    hostname=_host,
    username=_user,
    password=_pass
)

stdin, stdout, stderr = ssh_client.exec_command('cat /etc/os-release')
print(stdout.read().decode('utf-8'))
# print(stderr.read().decode('utf-8'))
print("SUDO")

stdin, stdout, stderr = ssh_client.exec_command("sudo -S ls -al /root/")
stdin.write(' \n')
print(stdout.read().decode('utf-8'))
# print(stderr.read().decode('utf-8'))


# # Download file
# ftp_client=ssh_client.open_sftp()
# ftp_client.get(‘remotefileth’,’localfilepath’)
# ftp_client.close()

# # Upload file
# ftp_client=ssh.open_sftp()
# ftp_client.put(‘localfilepath’,remotefilepath’)
# ftp_client.close()