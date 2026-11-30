# Reduce Reuse Recycle

by kannrisha

---

## Flag

```
COMPFEST18{adjfaf392uj23itjajfaiwojgiasdoljgadspgjiasdpg}
```

## Description
oprec netsos -> ethack -> oprec compfest

## Difficulty
medium-hard

## Hints
* The buffer and vector are neighbors in the same object.
* The bug is in the input path, not the menu logic.

## Tags
pwn, c++, overflow, std::vector

## Deployment
- The CTFd container plugin builds and publishes this directory as a per-team
  container image. It injects the instance flag through the `FLAG` environment
  variable and allocates the external port automatically.
- For a local test, build and run the image from the challenge root:
  ```bash
  docker build -t reduce-reuse-recycle .
  docker run --rm -e 'FLAG=COMPFEST18{local_test_flag}' -p 1337:1337 reduce-reuse-recycle
  ```
- The container listens on port `1337`.
- Connect with:
  ```bash
  nc 127.0.0.1 1337
  ```

## Notes
Container challenges must include a `Dockerfile` and must not include a Docker
Compose file so the deployment workflow can build and publish the image.
