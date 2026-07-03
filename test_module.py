#!/usr/bin/env python3

import shutil
from time import sleep
from sys import argv
import subprocess
import random
import os
import re

no_err = True
err_log = ""
deduct = 0

"""

Main

"""


def usage_and_die():
    print('Usage: sudo ./test_module.py /path/to/kmod.ko '
          '<test> <operationsize> <count> <offset>')
    print(' - test  : This should change based on operation. read/write/read-variable/write-variable.\n'
          ' - operationsize : The size of the read/write operation.\n'
          ' - count : The number of times to perform the operation.\n'
          ' - offset : The offset for readoffset/writeoffset. If 0, executes read/write')
    print('This script MUST be run as root and you MUST have compiled '
          'your kernel module before running.')
    exit(1)


if __name__ == "__main__":

    if os.geteuid() != 0:
        usage_and_die()

    if len(argv) != 7:
        usage_and_die()

    source_code_path = argv[1]  # Path to src code
    timeout = int(argv[2])  # Timeout for the test case
    test = argv[3]
    operationsize = int(argv[4])
    count = int(argv[5])
    offset = int(argv[6])

    """

    Call ./test.sh with args and deduct accordingly.

    """


    points = 15 if test in ["read", "write"] else 5

    staged_kmod_path = "kmodule"

    if os.path.islink(staged_kmod_path) or os.path.isfile(staged_kmod_path):
        os.remove(staged_kmod_path)
    elif os.path.isdir(staged_kmod_path):
        shutil.rmtree(staged_kmod_path)
    
    shutil.copytree(os.path.abspath(source_code_path), staged_kmod_path)

    if test in ["read", "write"]:
         cmd = ["sudo", "./test.sh", test]
         label = test
    else:
        cmd  = ["sudo", "./test.sh", test, str(operationsize), str(count), str(offset)]
        label  = f"{test} {operationsize} {count} {offset}"
        
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        output = result.stdout + result.stderr
        return_code = result.returncode

        if return_code != 0:
            passed = False
            failmsg = f"test.sh returned code {return_code}"
        elif "[X] FAILED" in output:
            passed = False
            failed_index = output.find("[X] FAILED")
            failmsg = output[failed_index:].strip()
        elif "[*] PASSED" in output or "Tests Completed and Passed" in output:
            passed = True
            failmsg = ""
        else:
            passed = False
            failmsg = "no PASSED found in test output"
        
        if passed:
            print(f"[log]: {label} passed ({points}/{points})")
            print(f"[kmod]: Passed ({points}/{points})")
        else: 
            no_err = False
            deduct += points
            print(f"[log]: {label} failed: {failmsg} ({points}/{points})")
            print(output)
            print(f"[kmod]: Failed (0/{points})")

    except subprocess.TimeoutExpired as e:
        print(f"[log]: {label} timed out after {timeout} seconds (0/{points})")

        for stream in (e.stdout, e.stderr):
            if stream:
                if isinstance(stream, bytes):
                    stream = stream.decode("utf-8", errors="replace")
                print(stream, end="" if stream.endswith("\n") else "\n")
        print(f"[kmod]: Failed (0/{points})")
