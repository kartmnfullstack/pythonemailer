import subprocess
import sys

def test_cli_workflow():

    re = subprocess.run([sys.executable,"main.py",],input="D:/c.hsv\n",capture_output=True,text=True)
    e_msg = "Error: File not found. Check the drive letter, spelling, or hidden extensions."
    assert e_msg in re.stdout
    assert re.returncode == 1

def test_cli_success():
    re = subprocess.run([sys.executable,"main.py",],input="D:/c.csv\n",capture_output=True,text=True)
    s_msg = "Success! Valid CSV file found."
    assert s_msg in re.stdout
    assert re.returncode == 1
    