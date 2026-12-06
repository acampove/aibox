FROM quay.io/fedora/python-313:313 AS base
USER 0
RUN  mkdir -p /home/aibox
ENV  HOME=/home
RUN  curl -fsSL https://pixi.sh/install.sh | PIXI_VERSION=v0.83.0 sh
ENV  PATH="$HOME/.pixi/bin:${PATH}"

WORKDIR /home/aibox
COPY pixi.toml pixi.lock .
COPY . .
ENV  COLORTERM=truecolor
RUN  pixi run pip install .
