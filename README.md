# URL Shortener API

A containerized URL shortening backend built with FastAPI and PostgreSQL, with automated testing and a GitHub Actions CI/CD pipeline that builds and publishes versioned Docker images to Docker Hub.

## Overview

This project implements a REST API for shortening URLs.

A client sends a long URL to the `/shorten` endpoint. The application generates a unique 6-character short code and stores the mapping between the short code and the original URL in PostgreSQL.

The generated short code can then be used to redirect the client to the original URL.

The application is fully containerized using Docker and Docker Compose. Automated tests are executed through GitHub Actions, and Docker images are automatically published to Docker Hub after the tests pass.

---

## Motivation

The goal of this project was not only to implement a URL shortening service, but also to understand how a backend application can be packaged, tested, and delivered using modern software engineering practices.

The project focuses on:

- REST API development
- Database integration
- Containerization
- Multi-container orchestration with Docker Compose
- Automated testing
- Continuous Integration
- Automated Docker image publishing
- Docker image versioning using Git commit SHA

---

## Architecture

```text
                         Client
                           |
                           | HTTP
                           v
                  +-------------------+
                  |   FastAPI Backend  |
                  |      :8000         |
                  +---------+---------+
                            |
                            | SQLAlchemy
                            v
                  +-------------------+
                  |    PostgreSQL      |
                  |      :5432         |
                  +-------------------+
                            |
                            v
                     Docker Volume
                     postgres-data


                    CI/CD PIPELINE

Developer
    |
    | git push
    v
 GitHub Repository
    |
    v
GitHub Actions
    |
    +------------------+
    |                  |
    v                  |
 Run pytest            |
    |                  |
    | PASS             |
    v                  |
 Build Docker Image <---+
    |
    +------------------------------+
    |                              |
    v                              v
:latest                    :<Git Commit SHA>
    |                              |
    +---------------+--------------+
                    |
                    v
                Docker Hub