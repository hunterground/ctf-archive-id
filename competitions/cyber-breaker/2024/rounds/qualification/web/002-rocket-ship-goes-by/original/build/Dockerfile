FROM rust:1.80
WORKDIR /usr/src/rocket-ship-goes-by
RUN mkdir src && \
    echo "fn main() {}" > ./src/main.rs
COPY src/Cargo.toml .
RUN cargo build --release
COPY src/ .
RUN touch -a -m ./src/main.rs
RUN cargo build --release
WORKDIR /app
RUN mv /usr/src/rocket-ship-goes-by/* /app
RUN mv /app/flag.txt /flag.txt && \
    echo "Source code deleted. Try harder!" > /app/src/main.rs
USER nobody
ENTRYPOINT ["/app/target/release/rocket-ship-goes-by"]
