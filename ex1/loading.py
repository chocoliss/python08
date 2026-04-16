import sys
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import importlib.util
except Exception as e:
    print("installing dependecies with pip")
    print("$> pip install -r requirements.txt")
    print("$> python3 loading.py")
    print("# Should run analysis and create visualization\n")
    print("or")
    print("installing dependecies with poetry")
    print("$> poetry install")
    print("$> poetry run python loading.py")
    print("# Should run analysis and create visualization with Poetry environment")
    sys.exit()

import sys
import importlib
import importlib.metadata


def check_dependency(package_name: str) -> bool:
    spec = importlib.util.find_spec(package_name)
    return spec is not None


def get_version(package: str) -> str:
    try:
        return importlib.metadata.version(package)
    except importlib.metadata.PackageNotFoundError:
        return "NOT INSTALLED"


def check_all_dependencies() -> bool:
    packages = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "matplotlib": "Visualization ready",
    }

    all_ok = True
    print("Checking dependencies:")

    for package, description in packages.items():
        if check_dependency(package):
            version = get_version(package)
            print(f"[OK] {package} ({version}) - {description}")
        else:
            print(f"[MISSING] {package} - Install with:")
            print(f"  pip: pip install {package}")
            print(f"  Poetry: poetry add {package}")
            all_ok = False

    return all_ok


def run_analysis() -> None:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt  # ← the fix: import pyplot not matplotlib

    print("\nAnalyzing Matrix data...")

    data = np.random.randn(1000)
    print("Processing 1000 data points...")

    df = pd.DataFrame({"signal": data})

    print("Generating visualization...")
    plt.figure(figsize=(10, 6))
    plt.hist(df["signal"], bins=50, color="green", edgecolor="black")
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Signal Value")
    plt.ylabel("Frequency")
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...\n")

    if not check_all_dependencies():
        print("\nPlease install missing dependencies and try again.")
        sys.exit(1)

    run_analysis()


if __name__ == "__main__":
    main()