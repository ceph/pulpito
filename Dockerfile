FROM python:3.12-alpine
EXPOSE 8081
# Pick up security updates newer than the base image (e.g. ca-certificates)
RUN apk upgrade --no-cache && apk add --no-cache \
        curl \
        gcc \
        musl-dev \
        lsof && pip install -U pip

# Install dependencies:
COPY requirements.txt .
ADD . /pulpito
RUN pip3 install -r requirements.txt
RUN pip3 install /pulpito/.

# Run the application:
COPY config.py.in /pulpito/prod.py
WORKDIR /pulpito
CMD python3 run.py
