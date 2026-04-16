import pandas
import numpy
import matplotlib
import importlib.util
import sys

def check_dependency(package_name: str) -> bool:
    spec = importlib.util.find_spec(package_name)
    return spec is not None

import importlib.metadata

def get_version(package: str) -> str:
    try:
        return importlib.metadata.version(package)
    except importlib.metadata.PackageNotFoundError:
        return "NOT INSTALLED"


if __name__ == "__main__":
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    lst_pack = ["pandas", "numpy", "matplotlib"]
    for pack in lst_pack:
        result = check_dependency(pack)
        version = get_version(pack)
        print(result)
        print(version)