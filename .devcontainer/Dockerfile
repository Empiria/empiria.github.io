FROM debian:bookworm-slim

ARG HUGO_VERSION=0.167.0

RUN apt-get update && \
    apt-get install -y ca-certificates git curl just python3 && \
    rm -rf /var/lib/apt/lists/*

RUN ARCH=$(uname -m) && \
    if [ "$ARCH" = "aarch64" ]; then ARCH=arm64; else ARCH=amd64; fi && \
    curl -fL https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/hugo_extended_${HUGO_VERSION}_linux-${ARCH}.tar.gz | tar xz -C /usr/local/bin hugo
