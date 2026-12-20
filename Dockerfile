FROM quay.io/fedora/python-313:313 AS base
USER 0
RUN  mkdir -p /home/aibox
ENV  HOME=/home
RUN  curl -fsSL https://pixi.sh/install.sh | sh
ENV  PATH="$HOME/.pixi/bin:${PATH}"
WORKDIR /home/aibox

FROM base AS aibox-dev
RUN  pixi global install yazi
ENV  COLORTERM=truecolor

FROM base AS aibox-cicd
COPY . .
RUN  pixi install
ENV  COLORTERM=truecolor
