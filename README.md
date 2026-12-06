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

the configuration is in `~/.config/aibox/envs.yaml`, which holds:

```yaml
environments:
    env_1 : envs/env_1.yaml
    env_2 : envs/env_2.yaml
    ...
```

where each entry holds the configuration for an environment and each environment
looks like:

```yaml
mounts:
    - /source/mount:/target/mount:ro # Follows podman syntax
variables:
    GEMINI_KEY : '$GEMINI'
```

here `GEMINI` must exist in the environment before calling `aibox`
