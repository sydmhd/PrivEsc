import subprocess
import os
import sys

#!/usr/bin/env python3

def check_sudo_permissions():
    """Check sudo permissions without password"""
    try:
        result = subprocess.run(['sudo', '-l'], capture_output=True, timeout=5)
        if result.returncode == 0:
            print("[+] Sudo permissions:\n", result.stdout.decode())
    except Exception as e:
        print("[-] Sudo check failed:", str(e))

def check_suid_binaries():
    """Find SUID binaries"""
    try:
        result = subprocess.run(['find', '/', '-perm', '-4000', '-type', 'f'], 
                              capture_output=True, timeout=10)
        print("[+] SUID binaries found:")
        print(result.stdout.decode()[:500])
    except Exception as e:
        print("[-] SUID check failed:", str(e))

def check_writable_files():
    """Check for writable system files"""
    important_files = ['/etc/passwd', '/etc/shadow', '/root', '/etc/sudoers']
    for file in important_files:
        if os.access(file, os.W_OK):
            print(f"[!] WARNING: {file} is writable!")

def check_kernel_version():
    """Check kernel version for known exploits"""
    try:
        result = subprocess.run(['uname', '-r'], capture_output=True)
        print("[+] Kernel version:", result.stdout.decode().strip())
    except Exception as e:
        print("[-] Kernel check failed:", str(e))

if __name__ == "__main__":
    print("=== Linux Privilege Escalation Check ===\n")
    check_sudo_permissions()
    check_writable_files()
    check_kernel_version()
    check_suid_binaries()
    print("\n=== Check Complete ===")
