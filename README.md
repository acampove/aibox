<p align="center">
  <img src="assets/image.png" alt="AIBOX logo" width="300">
</p>

# AIBOX

Wrapper around `pi` and `podman` to offer a containerized environment where
`pi` will run.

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
