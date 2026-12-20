# DevOps Lab: Docker, Kubernetes, Ansible and CI/CD

![CI](https://github.com/Fathi-2026/devops-lab/actions/workflows/ci.yml/badge.svg)

A small Python web service that I containerised with Docker, deployed to a local Kubernetes
cluster (kind), automated end to end with Ansible, and tested with a GitHub Actions pipeline.

## How it works

    Ansible playbook -> installs kind + kubectl -> creates a Kubernetes cluster
                     -> builds the Docker image -> loads it into the cluster
                     -> applies the manifests   -> smoke-tests /health

    GitHub Actions: tests > YAML and Ansible lint > image build > manifest validation > end-to-end on kind

## Tech used

Python (Flask, gunicorn), Docker, Kubernetes (kind, kubectl), Ansible (roles, variables, idempotent tasks),
GitHub Actions, pytest, yamllint, ansible-lint, kubeconform.

## Run it yourself

Requires Docker, Python 3.10+, and Linux, macOS or WSL2.

    python3 -m venv .venv && source .venv/bin/activate
    pip install ansible-core pytest -r app/requirements.txt
    cd ansible && ansible-playbook playbook.yml
    curl http://localhost:8080/health

## What I tested

- Deleted a pod: Kubernetes started a replacement within seconds to keep 2 replicas running.
- Scaled the Deployment from 2 to 4 and back to 2 replicas. New pods only received traffic after their readiness probe passed.
- Rolled out version 1.0.1 with a rolling update (no downtime), then rolled back with `kubectl rollout undo`.
- Deleted the whole cluster and rebuilt it with one command: `ansible-playbook playbook.yml`.
- Ran the Ansible playbook twice to confirm it is idempotent (second run: `changed=0` for the setup tasks).

## What I learned

This was my first project that connects Docker, Kubernetes, Ansible and CI/CD, and I built it step by step in WSL2 on Windows. The hardest part was the environment, not the code: Docker Desktop had to be running, my Python virtual environment had to be active, and files saved from Windows had the wrong line endings, which the GitHub Actions pipeline caught for me. Fixing these taught me to read error messages carefully and to let automated checks review my work.

The most interesting part was seeing Kubernetes keep the system in the state I described. When I deleted a pod it started a new one, and a rolling update replaced the pods with no downtime and could be rolled back. With Ansible I learned why idempotent tasks matter, because I could delete the cluster and rebuild everything with one command. Next I want to add monitoring and image scanning, and learn how these tools are used in production.

## Next improvements

- Only rebuild the image in Ansible when the code changes.
- Add monitoring with Prometheus and Grafana.
- Add image scanning with Trivy in the pipeline.

