FROM golang:1.23-bullseye

WORKDIR /app

COPY src/go.mod .
COPY src/go.sum .
COPY src/main.go .

RUN go mod download && go build -ldflags "-s -w" -o hades-gate

CMD ["/bin/sh"]

