# Admin Will Read It

by Devan

---

## Flag

```text
COMPFEST18{http_only_does_not_stop_same_origin_xss_92d4b7e6ac}
```

## Description

The Hacker Class feedback board lets participants format their reports with a small HTML subset. The review team promises to read every reported post.

Credentials:

```text
Username: player
Password: training123
```

## Difficulty

Medium

## Tags

Web, stored XSS, browser

## Deployment

Requirements:

- Docker Engine 24 or newer.
- Docker Compose v2.
- At least 768 MB of available memory for the browser worker.

Start the service:

```bash
docker compose up --build --detach
```

The local service is available at `http://localhost:8003`.

Stop the service:

```bash
docker compose down
```

## Verification

Run the official solver after the service is healthy:

```bash
python writeup/solver.py
```

The solver accepts `BASE_URL` to target a different deployment.
