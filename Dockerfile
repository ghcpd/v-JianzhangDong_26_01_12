FROM python:3.11-slim
WORKDIR /usr/src/app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# default: run the test suite
CMD ["/bin/sh", "-c", "./run_test.sh"]
