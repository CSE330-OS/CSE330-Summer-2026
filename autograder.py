#!/bin/python3

__copyright__   = "Copyright 2026, VISA Lab"
__license__     = "MIT"

"""
File: autograder.py
Author: Kritshekhar Jha
"""
import os
import glob
import logging
import pandas as pd
from pathlib import Path

from utils import *
from grade_project4 import *

parser = argparse.ArgumentParser(description='Project path')
parser.add_argument('--mode', type=str, required=False, choices=['start', 'resume'], help='grading mode', default='start')

args            = parser.parse_args()
arg_mode        = args.mode

grade_project           = "Project-4"
roster_csv              = 'class_roster.csv'
grader_results_csv      = f'Project-4-grades.csv'
zip_folder_path         = f'submissions/'
test_module_script      = f'{os.getcwd()}/test_module.py'
total_num_test_cases    = 16
resume_test_case        = 1
test_cases = [
    (1,  45, "read", 0, 0, 0),
    (2,  45, "write", 0, 0, 0),
    (3,  45, "read-variable", 512, 1, 0),
    (4,  75, "write-variable", 512, 1, 0),
    (5,  150, "read-variable", 512, 1024, 0),
    (6,  45, "write-variable", 512, 100000, 0),
    (7,  120, "read-variable", 2048, 100000, 0),
    (8,  120, "write-variable", 8192, 10000, 0),
    (9,  45, "read-variable", 16384, 10000, 0),
    (10, 45, "write-variable", 131072, 768, 0),
    (11, 75, "read-variable", 512, 10000, 131072),
    (12, 45, "write-variable", 2048, 10000, 16384),
    (13, 45, "read-variable", 16384, 10000, 1048576),
    (14, 100, "read-variable", 8192, 100, 134217728),
    (15, 100, "write-variable", 8192, 512, 402653184),
    (16, 300, "write-variable", 393216, 1024, 402653184),
]

log_file = 'autograder.log'
logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
        )
logger = logging.getLogger()

print_and_log(logger, f'+++++++++++++++++++++++++++++++ CSE330 Autograder  +++++++++++++++++++++++++++++++')
print_and_log(logger, "- 1) The script will first look up for the zip file following the naming conventions as per project document")
print_and_log(logger, "- 2) The script will then do a sanity check on the zip file to make sure all the expected files are present")
print_and_log(logger, "- 3) Execute the test cases as per the Grading Rubrics")
print_and_log(logger, "++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

print_and_log(logger, f'++++++++++++++++++++++++++++ Autograder Configurations ++++++++++++++++++++++++++++')
print_and_log(logger, f"Grade Project: {grade_project}")
print_and_log(logger, f"Class Roster: {roster_csv}")
print_and_log(logger, f"Zip folder path: {zip_folder_path}")
print_and_log(logger, "++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

roster_df 	     = pd.read_csv(roster_csv)
restart_required = False
err_at_tc        = 0

if args.mode == 'resume':
	# If mode is 'resume', find the last row of the file
	total_graded_students, resume_test_case, grades_df, previous_grade_points, previous_grade_comments = reload_graded_results(logger, grader_results_csv, "resume", total_num_test_cases)
else:
	#Create a blank grades csv
	grades_df = create_dummy_results_csv(logger, roster_df, grader_results_csv, total_num_test_cases)

for index, row in roster_df.iterrows():

    first_name  = row['First Name']
    last_name   = row['Last Name']
    name        = f"{row['Last Name']} {row['First Name']}"
    asuid       = row['ASUID']

    if args.mode == 'resume' and index < total_graded_students:
        continue

    print_and_log(logger, f'++++++++++++++++++ Grading for {last_name} {first_name} ASUID: {asuid} +++++++++++++++++++++')
    restart_required    = False
    grade_points 	    = 0
    grade_comments 	    = ""
    pattern 		    = os.path.join(zip_folder_path, f'*-{asuid}*.zip')
    zip_files 		    = glob.glob(pattern)

    if args.mode == 'resume':
        if previous_grade_points:
            grade_points            = previous_grade_points
            previous_grade_points   = 0
        else:
            grade_points = 0
        if previous_grade_comments:
            grade_comments          = previous_grade_comments
            previous_grade_comments = ""
        else:
            grade_comments = ""

    if zip_files and os.path.isfile(zip_files[0]):

        zip_file 	= zip_files[0]
        sanity_pass = False

        extracted_folder = f'extracted'
        del_directory(logger, extracted_folder)
        extract_zip(logger, zip_file, extracted_folder)

        grades_df.loc[grades_df['ASUID'] == asuid, 'Submission-Found'] = "Pass"

        km_c                = check_file_exists(logger, "extracted/source_code/kmod-main", [".c"])
        km_ioctl            = check_file_exists(logger, "extracted/source_code/kmod-ioctl", [".c"])
        km_makefile         = check_file_exists(logger, "extracted/source_code/Makefile", [""])
        unwanted_files      = check_unwanted_files(logger, extracted_folder)

        if km_c and km_makefile and km_ioctl:
            sanity_pass     = True
            sanity_status   = "Pass"
            sanity_comments = "Unzip submission and check folders/files: PASS. Enough files found to proceed with grading."
        else:
            sanity_pass     = False
            sanity_status   = "Fail"
            sanity_comments = f"Unzip submission and check folders/files: FAIL. All expected files not found. Please check if the zip follows the correct structure as per the project document."

        grade_comments  += sanity_comments
        grades_df.loc[grades_df['ASUID'] == asuid, 'Sanity-Test'] = sanity_status
        grades_df.loc[grades_df['ASUID'] == asuid, 'Sanity-logs'] = sanity_comments
        grades_df.loc[grades_df['ASUID'] == asuid, 'Zip-logs']    = sanity_comments

        if sanity_pass:
            test_results = {}

            cse330_grader  = grader_project4(logger, asuid)

            for num, timeout, test, operationsize, count, offset in test_cases:
                # Skip to the appropriate test case in resume mode.
                if args.mode == 'resume' and num < resume_test_case:
                    continue

                grades_df.loc[grades_df['ASUID'] == asuid, 'Grading-Status'] = "In-progress"
                res = {}
                restart_required = False

                restart_required, result    = cse330_grader.execute_kernel_module(asuid, extracted_folder, test_module_script, timeout, num, test, operationsize, count, offset)
                res[f'tc_{num}'] = result

                update_test_case_result(grades_df, asuid, num, res)
                test_results[f"tc_{num}"]   = result
                grade_comments              += result[1] + "\n"
                grades_df.to_csv(grader_results_csv, mode='w', header=True, index=False)

                if restart_required:
                    err_at_tc = num
                    break

            grade_points = sum(float(val[2]) for val in test_results.values()  if isinstance(val, list) and len(val) > 2 and isinstance(val[2], (int, float)))
            #grade_points = grade_points/3
            if grade_points == 99.99: grade_points = 100

            penalty_message = ""
            if unwanted_files:
                # -5 pts for files outside the expected submission structure
                grade_points   -= 5
                file_list       = ", ".join(unwanted_files[:10])
                if len(unwanted_files) > 10:
                    file_list += f", and {len(unwanted_files) - 10} more"
                message         = f"[Grade-Penalty] Points deducted: 5. Unwanted file(s) found: {file_list}."
                penalty_message = message
                grade_comments += "\n" + message
                print_and_log(logger, message)

            if grade_points < 0: grade_points = 0
            print_and_log(logger, "--------------------------------------------------------")
            print_and_log(logger, f"Total Grade Points: {grade_points}")
            print_and_log(logger, "--------------------------------------------------------")
            grades_df.loc[grades_df['ASUID'] == asuid, "Total grades"] = grade_points
            grades_df.loc[grades_df['ASUID'] == asuid, 'Grading-Status'] = "Done"

            del_directory(logger, extracted_folder)


        else:
            for idx, num in enumerate(range(1, total_num_test_cases + 1)):
                results={}
                results[f'tc_{num}'] = ["Failed", sanity_comments, 0, sanity_comments]
                update_test_case_result(grades_df, asuid, num, results)

            grades_df.loc[grades_df['ASUID'] == asuid, 'Grading-Status'] = "Done"
            grades_df.loc[grades_df['ASUID'] == asuid, "Total grades"] = 0
            grade_comments += sanity_comments
            del_directory(logger, extracted_folder)

    else:
        sanity_pass     = False
        sanity_status   = "Fail"
        sanity_comments  = f"Submission File (.zip) not found for {asuid}."
        print_and_log_error(logger, sanity_comments)
        grade_comments      	+= f"{sanity_comments} There is a possiblity that student has either misspelled their asuid or student did not submit the assignment. Kindly validate manually."
        print_and_log_error(logger, f"{sanity_comments} There is a possiblity that student has either misspelled their asuid or student did not submit the assignment. Kindly validate manually.")

        grades_df.loc[grades_df['ASUID'] == asuid, 'Submission-Found']  = sanity_status
        grades_df.loc[grades_df['ASUID'] == asuid, 'Zip-logs']          = sanity_comments
        grades_df.loc[grades_df['ASUID'] == asuid, 'Sanity-logs']       = sanity_comments
        grades_df.loc[grades_df['ASUID'] == asuid, 'Sanity-Test']       = sanity_status
        grades_df.loc[grades_df['ASUID'] == asuid, 'Grading-Status']    = "Done"

        for idx, num in enumerate(range(1, total_num_test_cases + 1)):
            results={}
            results[f'tc_{num}'] = ["Failed", sanity_comments, 0, grade_comments]
            update_test_case_result(grades_df, asuid, num, results)

        grades_df.loc[grades_df['ASUID'] == asuid, "Total grades"] = 0

    if restart_required:
        print_and_log (logger, f'!!!!!!! WARNING !!!!!! : Error encountered while grading for student {last_name} {first_name}. Please reboot your vm and rerun the autograder in resume mode')
        print_and_log(logger, "++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
        if err_at_tc == total_num_test_cases:
            grades_df.loc[grades_df['ASUID'] == asuid, 'Grading-Status']    = "Done"

        grades_df.to_csv(grader_results_csv, mode='w', header=True, index=False)
        break
    else:
        grades_df.to_csv(grader_results_csv, mode='w', header=True, index=False)

    print_and_log(logger, f"Grading completed for {last_name} {first_name} ASUID: {asuid}")
    print_and_log(logger, "++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

    logger.handlers[0].flush()

print_and_log(logger, f"Grading complete for {grade_project}. Check the {grader_results_csv} file.")
