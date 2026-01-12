FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN python -m pip install --upgrade pip \
    && pip install -r requirements.txt
# run tests by default
CMD ["/bin/sh", "-c", "python -m pytest -q"]
