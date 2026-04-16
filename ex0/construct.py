import os
import site
import sys


def in_venv() -> bool:
    if sys.prefix == sys.base_prefix:
        return True
    return False


def main() -> None:
    print("\nMATRIX STATUS:", end="")
    if in_venv():
        print("You're still plugged in")
        print("\nCurrent Python: ", sys.prefix)
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env\n"
              "source matrix_env/bin/activate # On Unix\n""matrix_env\\Scripts\\activate # On Windows\n"
                "\nThen run this program again.")
        return
    else:
        print("Welcome to the construct")
        print("\nCurrent Python: ", os.path.basename(sys.prefix))
        print("Environment Path: ", sys.prefix)
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")
        print("\nPackage installation path:")
        paths = site.getsitepackages()
        for p in paths:
            print(p)
        print()
        return


if __name__ == "__main__":
    main()