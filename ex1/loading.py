import importlib
import sys


REQUIRED_PACKAGES = [
    "pandas",
    "numpy",
    "matplotlib",
]

OPTIONAL_PACKAGES = [
    "requests",
]


def check_package(package_name: str) -> bool:
    try:
        importlib.import_module(package_name)
        return True
    except ImportError:
        return False


def get_package_version(package_name: str) -> str:
    try:
        module = importlib.import_module(package_name)
        version = getattr(module, "__version__", "unknown")
        return str(version)
    except Exception:
        return "unknown"


def show_missing_dependencies() -> None:
    print("Missing required dependencies detected.")
    print("Install with pip:")
    print("pip install -r requirements.txt")
    print()
    print("Install with Poetry:")
    print("poetry install")
    sys.exit(1)


def check_dependencies() -> bool:
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")

    all_present = True

    for package in REQUIRED_PACKAGES:
        if check_package(package):
            version = get_package_version(package)
            print(f"[OK] {package} ({version}) - Ready")
        else:
            print(f"[MISSING] {package} - Not installed")
            all_present = False

    for package in OPTIONAL_PACKAGES:
        if check_package(package):
            version = get_package_version(package)
            print(f"[OK] {package} ({version}) - Optional support")

    return all_present


def run_analysis() -> None:
    import matplotlib.pyplot as plt
    import numpy as np
    print("Analyzing Matrix data...")

    data = np.random.normal(loc=50, scale=15, size=10000)

    print("Processing 1000 data points...")
    print("Generating visualization...")

    plt.hist(data, bins=200)
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Signal Strength")
    plt.ylabel("Frequency")
    plt.savefig("matrix_analysis.png")

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    if not check_dependencies():
        show_missing_dependencies()
    run_analysis()


if __name__ == "__main__":
    main()
