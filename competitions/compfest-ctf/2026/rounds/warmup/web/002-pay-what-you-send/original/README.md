# Pay What You Send

by Devan

---

## Flag

```text
COMPFEST18{the_server_sets_the_price_31b6e0c4fa}
```

## Description

The Hacker Class merchandise store has introduced a streamlined checkout API. Your account starts with a small training balance, but the collector pin is far beyond your budget.

Credentials:

```text
Username: player
Password: training123
```

## Difficulty

Easy-Medium

## Tags

Web, API, business logic

## Deployment

Requirements:

- Docker Engine 24 or newer.
- Docker Compose v2.

Start the service:

```bash
docker compose up --build --detach
```

The local service is available at `http://localhost:8002`.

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
