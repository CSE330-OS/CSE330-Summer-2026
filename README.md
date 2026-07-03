## CSE 330 (Operating Systems) Summer 2026 - Project 4

This is the individual test case testing script for CSE330 Summer 2026 Project 4

### How to run your code

Create a folder named kmodule and place the following:
                    -Makefile
                    -kmod-main.c
                    -kmod-ioctl.c

The usage of the ./test.sh script is as follows:
                    sudo ./test.sh <test> <operationsize> <count> <offset>

                    <test> : read, write, read-variable, or write-variable. The code is provided under ‘testcases/’
	                <operationsize> : The size in READ/WRITE/READOFFSET/WRITEOFFSET.
	                <count> : Number of operations to perform.
	                <offset> : Offset for READOFFSET/WRITEOFFSET. If 0, executes READ/WRITE.

Run the command according to the test cases to check if your code is working as expected:

                    Test Case 1:   sudo ./test.sh read 
                    Test Case 2:   sudo ./test.sh write
                    Test Case 3:   sudo ./test.sh read-variable 512 1 0
                    Test Case 4:   sudo ./test.sh write-variable 512 1 0
                    Test Case 5:   sudo ./test.sh read-variable 512 1024 0
                    Test Case 6:   sudo ./test.sh write-variable 512 100000 0
                    Test Case 7:   sudo ./test.sh read-variable 2048 100000 0
                    Test Case 8:   sudo ./test.sh write-variable 8192 10000 0
                    Test Case 9:   sudo ./test.sh read-variable 16384 10000 0
                    Test Case 10: sudo ./test.sh write-variable 131072 768 0
                    Test Case 11: sudo ./test.sh read-variable 512 10000 131072
                    Test Case 12: sudo ./test.sh write-variable 2048 10000 16384
                    Test Case 13: sudo ./test.sh read-variable 16384 10000 1048576
                    Test Case 14: sudo ./test.sh read-variable 8192 100 134217728
                    Test Case 15: sudo ./test.sh write-variable 8192 512 402653184
                    Test Case 16: sudo ./test.sh write-variable 393216 1024 402653184

The correct output of the test cases can be found under 'outputs/'. The test.sh script will automatically check the module output against the correct output. Be sure to use sudo as the script will attempt to insert your kernel module. 
 
# Autograder for Project 4

Make sure that you use the provided autograder and follow the instructions below to test your project submission. Failure to do so may cause you to lose all the project points and there will be absolutely no second chance.

- Download the zip file you submitted from Canvas. 
- Download the autograder from GitHub: `https://github.com/CSE330-OS/CSE330-Summer-2026.git`
  - In order to clone the GitHub repository follow the below steps:
  - `git clone https://github.com/CSE330-OS/CSE330-Summer-2026.git`
  - `cd CSE330-Summer-2026/`
  - `git checkout project-4`
- Create a directory `submissions` in the CSE330-Summer-2026 directory and move your zip file to the submissions directory.

## Prepare to run the autograder
- Install all the dependencies using the provided script `install.sh`
- Populate the `class_roster.csv`
- Since this script sends read and write requests using `test.sh` and multiple files from testcase, it ***MUST*** be run with `sudo`.

## Run the autograder
- To run the autograder:
                         ```source .venv/bin/activate```
                         ```sudo ./.venv/bin/python autograder.py```
- The autograder will look for submissions for each entry present in the class_roster.csv
- For each submission the autograder:
  - Extracts the required files from the submission and parses the entries.
  - Test the project as per the grading rubrics and allocate grade points.
    
## Sample Output

```
linustorvalds@cse330:~/Project-4/autograder$ source .venv/bin/activate
(.venv) linustorvalds@cse330:~/Project-4/autograder$ python3 autograder.py 
+++++++++++++++++++++++++++++++ CSE330 Autograder  +++++++++++++++++++++++++++++++
- 1) The script will first look up for the zip file following the naming conventions as per project document
- 2) The script will then do a sanity check on the zip file to make sure all the expected files are present
- 3) Execute the test cases as per the Grading Rubrics
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
++++++++++++++++++++++++++++ Autograder Configurations ++++++++++++++++++++++++++++
Grade Project: Project-4
Class Roster: class_roster.csv
Zip folder path: submissions/
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Found a old version of grading results. Getting rid of it.
++++++++++++++++++ Grading for Torvalds Linus ASUID: 1225754101 +++++++++++++++++++++
Submission file: submissions/project-4-1225754101.zip unzipped to folder: extracted
[Sanity check] File found: extracted/source_code/kmod-main.c
[Sanity check] File found: extracted/source_code/kmod-ioctl.c
[Sanity check] File found: extracted/source_code/Makefile
[Sanity check] No unwanted files found.
----------------- Executing Test-Case:1 ----------------
Running test case 1: test=read, operationsize=0, count=0, offset=0
[sudo: authenticate] Password:      
Test Case 1: Script Output: [log]: read passed (15/15)
[kmod]: Passed (15/15)

----------------- Executing Test-Case:2 ----------------
Running test case 2: test=write, operationsize=0, count=0, offset=0
Test Case 2: Script Output: [log]: write passed (15/15)
[kmod]: Passed (15/15)

----------------- Executing Test-Case:3 ----------------
Running test case 3: test=read-variable, operationsize=512, count=1, offset=0
Test Case 3: Script Output: [log]: read-variable 512 1 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:4 ----------------
Running test case 4: test=write-variable, operationsize=512, count=1, offset=0
Test Case 4: Script Output: [log]: write-variable 512 1 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:5 ----------------
Running test case 5: test=read-variable, operationsize=512, count=1024, offset=0
Test Case 5: Script Output: [log]: read-variable 512 1024 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:6 ----------------
Running test case 6: test=write-variable, operationsize=512, count=100000, offset=0
Test Case 6: Script Output: [log]: write-variable 512 100000 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:7 ----------------
Running test case 7: test=read-variable, operationsize=2048, count=100000, offset=0
Test Case 7: Script Output: [log]: read-variable 2048 100000 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:8 ----------------
Running test case 8: test=write-variable, operationsize=8192, count=10000, offset=0
Test Case 8: Script Output: [log]: write-variable 8192 10000 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:9 ----------------
Running test case 9: test=read-variable, operationsize=16384, count=10000, offset=0
Test Case 9: Script Output: [log]: read-variable 16384 10000 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:10 ----------------
Running test case 10: test=write-variable, operationsize=131072, count=768, offset=0
Test Case 10: Script Output: [log]: write-variable 131072 768 0 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:11 ----------------
Running test case 11: test=read-variable, operationsize=512, count=10000, offset=131072
Test Case 11: Script Output: [log]: read-variable 512 10000 131072 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:12 ----------------
Running test case 12: test=write-variable, operationsize=2048, count=10000, offset=16384
Test Case 12: Script Output: [log]: write-variable 2048 10000 16384 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:13 ----------------
Running test case 13: test=read-variable, operationsize=16384, count=10000, offset=1048576
Test Case 13: Script Output: [log]: read-variable 16384 10000 1048576 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:14 ----------------
Running test case 14: test=read-variable, operationsize=8192, count=100, offset=134217728
Test Case 14: Script Output: [log]: read-variable 8192 100 134217728 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:15 ----------------
Running test case 15: test=write-variable, operationsize=8192, count=512, offset=402653184
Test Case 15: Script Output: [log]: write-variable 8192 512 402653184 passed (5/5)
[kmod]: Passed (5/5)

----------------- Executing Test-Case:16 ----------------
Running test case 16: test=write-variable, operationsize=393216, count=1024, offset=402653184
Test Case 16: Script Output: [log]: write-variable 393216 1024 402653184 passed (5/5)
[kmod]: Passed (5/5)

--------------------------------------------------------
Total Grade Points: 100.0
--------------------------------------------------------
Removed extracted folder: extracted
Grading completed for Torvalds Linus ASUID: 1225754101
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Grading complete for Project-4. Check the Project-4-grades.csv file.
(.venv) linustorvalds@cse330:~/Project-4/autograder$ 
```

