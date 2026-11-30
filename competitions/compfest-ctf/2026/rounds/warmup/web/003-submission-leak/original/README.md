# Submission Leak

by Devan

---

## Flag

```text
COMPFEST18{authorization_checks_belong_on_every_object_8f1c2a9d70}
```

## Description

The Hacker Class submission portal has finally received an API upgrade. Review your work, follow recent activity, and make sure nobody submitted anything they should not have.

Credentials:

```text
Username: player
Password: training123
```

## Difficulty

Easy

## Tags

Web, API, access control

## Deployment

Requirements:

- Docker Engine 24 or newer.
- Docker Compose v2.

Start the service:

```bash
docker compose up --build --detach
```

The local service is available at `http://localhost:8001`.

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
