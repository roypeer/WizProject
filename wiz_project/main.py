
# main (where the file is run) defines the sys.path (PYTHONPATH)
from package_boilerplate_two_utils import UtilA, UtilB

import matplotlib

def print_hi(name):
    utilA = UtilA()
    utilB = UtilB()
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press F9 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
