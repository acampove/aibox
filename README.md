# AIBOX

Wrapper around `pi` and `podman` to offer a containerized environment where
`pi` will run.

- To open a shell with pi already running:

```bash
aibox
```

- To override the default configuration:

```bash
aibox -c config.yaml
```

The configuration will allow the following structure:

```yaml
mountpoints:
    label-of-first-mount:
        path       : /path/to/directory
        permissions: read
    label-of-second-mount:
        ...
```

To test the configuration run:

```bash
aibox -c config.yaml --test
```

