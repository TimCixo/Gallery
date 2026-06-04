# ZimaOS deployment

Gallery can run as a production-style Docker Compose application for ZimaOS or CasaOS-style hosts. This path does not use `run-app.py`, `npm run dev`, Vite dev server, `dotnet run`, or local desktop tooling.

## Runtime layout

- Frontend: React/Vite is built once and served by nginx.
- Backend: ASP.NET Core is published as a .NET 9 application and runs on port `5000` inside the backend container.
- Public port: `8095` on the host maps to nginx port `80`.
- Persistent data: `/DATA/AppData/gallery/App_Data` on the host maps to `/app/App_Data` in the backend container.
- Backend runtime data inside the volume:
  - SQLite database: `/app/App_Data/gallery.db`
  - media files: `/app/App_Data/Media`
  - preview cache: `/app/App_Data/PreviewCache`
  - ONNX model cache: `/app/App_Data/Models`

Deleting `/DATA/AppData/gallery/App_Data` deletes the SQLite database, uploaded media, generated previews, and downloaded model cache.

## Build locally with Docker Compose

Run from the repository root:

```bash
docker compose -f docker-compose.zima.yml up --build
```

Open:

```text
http://localhost:8095
```

Useful checks:

```bash
curl http://localhost:8095/api/health
docker compose -f docker-compose.zima.yml exec gallery-backend ffmpeg -version
docker compose -f docker-compose.zima.yml exec gallery-backend test -d /app/App_Data
```

The nginx frontend proxies `/api/` and `/media/` to the backend container. Frontend browser refreshes are handled by the SPA fallback to `index.html`.

## Import on ZimaOS

1. Copy or import `docker-compose.zima.yml` into the ZimaOS Compose app flow.
2. Ensure the host path `/DATA/AppData/gallery/App_Data` exists or let Docker create it.
3. Start the compose application.
4. Open `http://<zima-ip>:8095`.

The build-based compose file is useful when ZimaOS has access to the repository source. If you prefer prebuilt GHCR images, use `docker-compose.zima.images.yml` after the images are published.

For unauthenticated ZimaOS pulls, the GHCR packages must be public or otherwise accessible to the host. If the packages are private, log in to GHCR on the ZimaOS host before starting `docker-compose.zima.images.yml`.

## Update

For source builds:

```bash
git pull
docker compose -f docker-compose.zima.yml up --build -d
```

For GHCR images:

```bash
docker compose -f docker-compose.zima.images.yml pull
docker compose -f docker-compose.zima.images.yml up -d
```

The update commands recreate containers, but the bind-mounted `App_Data` directory remains on the host.
