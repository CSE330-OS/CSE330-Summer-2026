
__copyright__   = "Copyright 2026, VISA Lab"
__license__     = "MIT"

"""
File: grade_project4.py
Author: Kritshekhar Jha
Description: Grading script for Project-4
"""
import re
import os
import pdb
import time
import json
import shutil
import zipfile
import logging
import argparse
import textwrap
import threading
import subprocess

from utils import *

KM_TIMEOUT = 600

class grader_project4():
    def __init__(self, logger, asuid):
        self.logger                 = logger
        self.asuid                  = asuid

    def detect_insmod_failure(self, output):
        direct_error_phrases = [
            "insmod returned a non-zero exit code",
            "could not insert module",
            "could not load module",
        ]
        lowered_output = output.lower()
        if any(phrase in lowered_output for phrase in direct_error_phrases):
            return True

        failure_terms = [
            "error",
            "failed",
            "could not",
            "invalid",
            "operation not permitted",
            "permission denied",
            "file exists",
            "unknown symbol",
            "no such device",
            "required key not available",
        ]
        for line in lowered_output.splitlines():
            if "insmod" in line and any(term in line for term in failure_terms):
                return True

        return False

    def print_and_log(self, message):
        print(message)
        self.logger.info(message)

    def print_and_log_warn(self, message):
        print(message)
        self.logger.warn(message)

    def print_and_log_error(self, message):
        print(message)
        self.logger.error(message)

    def execute_kernel_module(self, asuid, extracted_folder, script_path, timeout, num, test, operationsize, count, offset):

        test_results        = {}
        comments            = ""
        tc_status           = ""
        tc_points           = 0
        kernel_module_err   = ""
        restart_required    = False

        try:
            self.print_and_log(f"----------------- Executing Test-Case:{num} ----------------")
            self.print_and_log(f"Running test case {num}: test={test}, operationsize={operationsize}, count={count}, offset={offset}")
            #extracted_folder    = f'extracted_{asuid}'
            #extract_zip(self.logger, zip_file, extracted_folder)
            source_code_path    = find_source_code_path(extracted_folder)
            result_kernel = subprocess.run(["sudo", "python3", script_path, source_code_path, str(timeout), str(test), str(operationsize), str(count), str(offset)],capture_output=True, text=True, check=True, timeout=KM_TIMEOUT)
            #pdb.set_trace()

            kernel_stdout_output = result_kernel.stdout
            kernel_stderr_output = result_kernel.stderr

            self.print_and_log(f"Test Case {num}: Script Output: {kernel_stdout_output}")
            comments += kernel_stdout_output
            tc_logs   = kernel_stdout_output

            if kernel_stderr_output:
                self.print_and_log_error(f"[TC-{num}-log]: Script Error: {kernel_stderr_output}")
                comments += kernel_stderr_output

            kmod_pattern = r"\[kmod\]:\s+(Passed|Failed)\s+\((\d+(?:\.\d+)?)/(\d+(?:\.\d+)?)\)"
            kmod_matches   = re.findall(kmod_pattern, kernel_stdout_output)
            kmod_match     = kmod_matches[-1] if kmod_matches else None
            combined_output = f"{kernel_stdout_output}\n{kernel_stderr_output}"
            insmod_failed   = self.detect_insmod_failure(combined_output)
            restart_err     = "!! kernel module insmod failure detected. Please reboot the VM and rerun the autograder in resume mode. !!"


            if kmod_match:
                kernel_status = kmod_match[0]
                kernel_pts    = float(kmod_match[1])
                kernel_total  = float(kmod_match[2])

                #pdb.set_trace()
                if kernel_status == "Passed":
                    tc_points       += kernel_pts
                    comments        += f"Test Case {num}: Passed with {kernel_pts} out of {kernel_total} points.\n"
                    tc_status       = "Passed"

                else:
                    if insmod_failed:
                        restart_required = True

                    tc_points           += kernel_pts
                    kernel_module_pass   = False
                    kernel_module_err    = f"Test Case {num}: Failed with {kernel_pts} out of {kernel_total} points because of error: {combined_output}"
                    if restart_required:
                        kernel_module_err += f"\n{restart_err}"
                    comments            += kernel_module_err + "\n"
                    tc_status            = "Failed"
                    tc_logs              = kernel_module_err
                    self.print_and_log_error(kernel_module_err)
            else:
                kernel_module_err    = f"Test Failed: For Test Case {num}."
                kernel_module_pass   = False
                comments            += kernel_module_err + "\n"
                tc_points            = 0
                tc_status            = "Failed"
                tc_logs              = kernel_module_err
                if insmod_failed:
                    restart_required = True
                    comments        += restart_err + "\n"
                    tc_logs         += f"\n{restart_err}"
                self.print_and_log_error(kernel_module_err)

        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, Exception)  as e:
            #pdb.set_trace()
            comments            += f"Error executing the script: {e}"
            exception_output     = f"{getattr(e, 'stdout', '') or ''}\n{getattr(e, 'stderr', '') or ''}\n{e}"
            if self.detect_insmod_failure(exception_output):
                restart_required = True
                comments        += "\n!! kernel module insmod failure detected. Please reboot the VM and rerun the autograder in resume mode. !!"
            kernel_module_status = "Failed"
            tc_points            = 0
            tc_status            = "Failed"
            if isinstance(e, subprocess.TimeoutExpired):
                comments        += str(e.stdout)
            tc_logs              = comments

        result = [tc_status, tc_logs, tc_points, comments]

        return restart_required, result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='CSE330 Autograder')
    parser.add_argument('--asuid', type=str, help='ASUID of the student')

    log_file = 'autograder.log'
    logging.basicConfig(filename=log_file, level=logging.INFO,
                        format='%(asctime)s - %(levelname)s - %(message)s')
    logger 	= logging.getLogger()
    args 	= parser.parse_args()
    asuid   = args.asuid
    aws_obj = grader_project4(logger, asuid)
