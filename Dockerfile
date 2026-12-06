FROM quay.io/fedora/python-313:313 AS base
USER 0
RUN  mkdir -p /home/aibox /home/env
ENV  HOME=/home
RUN  curl -fsSL https://pixi.sh/install.sh | PIXI_VERSION=v0.83.0 sh
ENV  PATH="$HOME/.pixi/bin:${PATH}"

RUN     pixi config set --global detached-environments /home/env
WORKDIR /home/aibox
COPY    . .
RUN     pixi install --frozen
CMD     ["pixi", "run", "pi"]
