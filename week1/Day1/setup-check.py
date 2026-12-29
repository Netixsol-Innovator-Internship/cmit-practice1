import platform
import sys
import pandas as pd
import pytest

print("=== Setup Check PASSED ===")
print("Python:", sys.version.split()[0])
print("Executable:", sys.executable)
print("Platform:", platform.platform())
print("pandas:", pd.__version__)
print("pytest:", pytest.__version__)