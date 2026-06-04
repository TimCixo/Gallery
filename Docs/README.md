# Documentation

This folder contains detailed project documentation that is intentionally kept out of the main README files.

## Repository-Level Docs

- [Architecture.md](Architecture.md): high-level system map, boundaries, and data flow

## Frontend Docs

- [Frontend/Modules.md](Frontend/Modules.md): module map of the React/Vite client
- [Frontend/Navigation-and-Search.md](Frontend/Navigation-and-Search.md): navigation, search, filters, and user-facing gallery flows

## Backend Docs

- [Backend/API.md](Backend/API.md): route groups, endpoint behavior, and request semantics
- [Backend/Modules.md](Backend/Modules.md): backend structure and responsibility map
- [Backend/Runtime-and-Storage.md](Backend/Runtime-and-Storage.md): runtime paths, storage rules, preview cache, upload and media processing behavior

## Deployment Docs

- [Deployment/ZimaOS.md](Deployment/ZimaOS.md): Docker Compose, nginx, GHCR image, and persistent storage path for production-style ZimaOS deployment

## Reading Order

1. Start with [../README.md](../README.md).
2. Read [Architecture.md](Architecture.md) for the system map.
3. Use frontend or backend README depending on where you are working.
4. Open the focused docs in `Frontend/` or `Backend/` when you need module-level or API-level detail.
5. Open [Deployment/ZimaOS.md](Deployment/ZimaOS.md) when you need the production Docker/ZimaOS path.
