# Dockerfile for Enterprise Feature Gateway
# Builds a lightweight image with dependencies pinned in requirements.txt

FROM python:3.14-slim

# set workdir inside container
WORKDIR /app

# copy only requirements first for caching
COPY requirements.txt .

# create virtualenv and install dependencies
RUN python -m venv .venv \
    && .venv/bin/python -m pip install --upgrade pip \
    && .venv/bin/python -m pip install -r requirements.txt

# copy application code
COPY . .

# ensure app directory is in PYTHONPATH
ENV PYTHONPATH=/app

# default command runs the test suite (override when running the server)
CMD [".venv/bin/python", "-m", "pytest", "--maxfail=1", "--disable-warnings", "-q"]
