import importlib
import sitecustomize
import pytest
import sys

# reload sitecustomize in case it was imported previously
importlib.reload(sitecustomize)

exit_code = pytest.main(["--maxfail=1", "--disable-warnings", "-q"])
# write results to log file as well
from pathlib import Path
log = Path("logs/test_run.log")
log.parent.mkdir(exist_ok=True)
# pytest output is already printed to stdout; we don't capture here.

sys.exit(exit_code)
