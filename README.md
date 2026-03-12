# import_subprocess

A small Linux privilege-escalation discovery script that checks for sudo permissions, writable files, kernel version, and SUID binaries.

## Usage

Run with Python 3:

```bash
python3 import_subprocess.py
```

Running some checks (like `find / -perm -4000`) may require elevated permissions.

## Files

- `import_subprocess.py`: the main script

## Notes

Use responsibly on systems you own or have permission to test.
