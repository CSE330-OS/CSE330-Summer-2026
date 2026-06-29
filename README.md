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
 
