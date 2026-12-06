#!/usr/bin/env bash

project=aibox

podman run -it --rm \
    --env http_proxy=http://127.0.0.1:8081 --env https_proxy=http://127.0.0.1:8081\
    --env HTTP_PROXY=http://127.0.0.1:8081 --env HTTPS_PROXY=http://127.0.0.1:8081\
    --network=host \
    localhost/$project bash -c "pixi shell"
