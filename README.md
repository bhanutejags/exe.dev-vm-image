# exe.dev-vm-image

Personal exe.dev image based on [exeuntu](https://github.com/boldsoftware/exeuntu).
Tools are listed in [`image-tools.toml`](image-tools.toml).

## New VM

```sh
ssh exe.dev new --image=ghcr.io/bhanutejags/exe.dev-vm-image:latest
```

## Local build

```sh
docker buildx build -t exe.dev-vm-image:dev .
```

[GitHub Actions](.github/workflows/build-publish.yml) publishes amd64 and arm64 images.
