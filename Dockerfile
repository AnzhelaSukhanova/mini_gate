FROM ubuntu:latest
LABEL authors="anzhela.sukhanova"

RUN apt-get update &&  \
    apt-get install -y python3-pip \
    python3-venv \
    iproute2

RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY . .
RUN pip install -r requirements.txt

RUN chmod 755 ./check.sh
CMD ["./check.sh"]