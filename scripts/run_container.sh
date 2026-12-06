#!/usr/bin/env bash

project=aibox
tmpdir=/tmp/aibox/pixi

podman run -it --rm \
    -v $tmpdir:/home/$project/.pixi \
    -v "$PIXI_PROJECT_ROOT:/home/$project" \
    -v "$PIXI_PROJECT_ROOT/.git:/home/$project/.git:ro" \
    --env http_proxy=http://127.0.0.1:8081 --env https_proxy=http://127.0.0.1:8081\
    --env HTTP_PROXY=http://127.0.0.1:8081 --env HTTPS_PROXY=http://127.0.0.1:8081\
    --network=host \
    localhost/$project "$@"
