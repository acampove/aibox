<p align="center">
  <img src="assets/image.png" alt="AIBOX logo" width="300">
</p>

# AIBOX

Wrapper around `pi` and `podman` to offer a containerized environment where
`pi` will run.


## Installation

AIBOX requires [Pixi](https://pixi.sh/latest/)

1. Download the ZIP or TAR.GZ archive from the [latest GitHub release](YOUR_GITHUB_RELEASES_URL).
2. Extract the archive.
3. Open a terminal in the extracted project directory.
4. Install the environment:

```bash
pixi install
```

### Running AIBOX

You can run AIBOX directly through Pixi:

```bash
pixi run aibox --help
```

Alternatively, activate the environment:

```bash
pixi shell
```

Then use the `aibox` command directly.

- To open a shell with pi already running for given environment do:

```bash
aibox enter ENVIRONMENT
```

the configuration is in `~/.config/aibox/envs/{name}.yaml`. Where 
the configuration for an environment looks like:

```yaml
mounts:
    - /source/mount:/target/mount:ro # Follows podman syntax
variables:
    GEMINI_KEY : '$GEMINI'
network  : host
```

here `GEMINI` must exist in the environment before calling `aibox`

## TODO:

- Base image needs to become a setting, at the moment it uses a python 3.13 image.
