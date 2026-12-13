# Image notes

- The image installs tools from [`image-tools.toml`](../image-tools.toml) at build time. Chezmoi owns personal config. Bash is the login shell; interactive Bash starts Starship.
- Native amd64 and arm64 builds resolve mise releases and symlink binaries into `/usr/local/bin`; runtime mise uses its normal paths. Weekly clean builds refresh tools set to `latest`.
- On exe.dev, `/usr/bin` can shadow `/usr/local/bin`. The Dockerfile replaces the base's old `/usr/bin/nvim`; older `btm` and `zoxide` copies come from VM provisioning, not the base image.
- A new VM once booted stale content immediately after a push, even with a digest pin. Verify the running VM before cutting over.

## Slim prototype

[`exeuntu-slim.patch`](../patches/exeuntu-slim.patch) applies to upstream `6ecba7441ba25fbeb28afe00abb882917a45b099`. It keeps systemd, exe.dev login/init, Pi, Shelley integration, and Chromium. It drops other coding agents, container engines, and runtime compiler toolchains. The published image still uses the full exeuntu base.

## Patch repair

```sh
gh workflow run repair-exeuntu-patch.yml --ref main \
  -f base_sha="$base_sha" -f upstream_sha="$upstream_sha"
```

Use full upstream commit SHAs. The [workflow](../.github/workflows/repair-exeuntu-patch.yml) tries the patch first and calls Pi only if it fails. It builds both architectures and uploads `exeuntu-slim-patch` for review; it does not publish an image or boot a VM. Dispatch without SHAs to check `OPENAI_API_KEY` only.
