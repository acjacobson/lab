# Lab

Lab is a small FastAPI web application for exercising application development, testing, container builds, and deployment workflows.

The first version serves mostly static pages, but it is structured as a normal web application so it can grow into a dynamic service later.

## Requirements

- Python 3.11+
- Node.js 22+, for the static game-engine tests
- Docker, for container builds and containerized runs
- curl, for smoke checks

## Local development

```bash
git clone https://github.com/example/lab.git
cd lab
./scripts/setup.sh
./scripts/test.sh
./scripts/run.sh
```

Open <http://127.0.0.1:8080>.

## Coastwatch

- [Campaign](https://lab.straylantern.com/games/coastwatch/)
- [Level 1: Dover](https://lab.straylantern.com/games/coastwatch/1)
- [Level 2: Sea Lion](https://lab.straylantern.com/games/coastwatch/2)
- [Level 3: France](https://lab.straylantern.com/games/coastwatch/3)
- [Level 4: Iron Harbor](https://lab.straylantern.com/games/coastwatch/4)
- [Level 5: The Lowlands](https://lab.straylantern.com/games/coastwatch/5)
- [Level 6: Industrial Heartland](https://lab.straylantern.com/games/coastwatch/6)

Open the campaign map to play in order and save progress in this browser.
For Quick Play, tap any mission on the title screen to start with sound.
Numbered links and `?level=1` through `?level=6` highlight a mission without starting it.

Coastwatch source: [`a1f1845`](https://github.com/acjacobson/coastwatch/commit/a1f1845a7bf1c45abbc5c0d28d217003900dd342).
Offline build SHA-256: `79479ed3dee4ef483e6b04a0e5b17ca66a8b88439541ef4a5c74a0f2a980eab9`.
To update, run `python3 build.py` in the canonical Coastwatch checkout and copy
`dist/index.html` to `lab/static/games/coastwatch/index.html` here. Update the source
revision and hash, test all mission links, and review the Lab diff before publishing.
No game repository credentials are needed at build or deployment time.

## Useful commands

```bash
./scripts/test.sh
./scripts/build.sh
BASE_URL=http://127.0.0.1:8080 ./scripts/smoke.sh
```

## Configuration

Copy `.env.example` if you need local environment overrides. Do not commit real `.env` files.

## Deployment

This repository builds a portable web application container. The app can be deployed anywhere that can build and run the Docker image.

For a local Docker Compose example, see `deploy/compose.example.yml`.

For the current production-style VM workflow, this repository deploys itself after CI passes on pushes to `main`. The VM must already be provisioned with Docker, a `deploy` user, the external `web` Docker network, and a Traefik proxy. Host provisioning is intentionally handled outside this application repository.

Required repository secrets for automatic deployment:

```text
DEPLOY_HOST
DEPLOY_USER
DEPLOY_SSH_KEY
DEPLOY_APP_DIR
LAB_HOSTNAME
```

Optional external smoke-test secret:

```text
DEPLOY_URL
```
