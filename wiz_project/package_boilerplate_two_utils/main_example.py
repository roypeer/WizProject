
# Main dictates sys.path so it can import...
from file_with_util_A import UtilA
from package_with_util_B import UtilB

if __name__ == "__main__":
    UtilA = UtilA()
    UtilB = UtilB()
    pass