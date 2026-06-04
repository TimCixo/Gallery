import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def read_text(relative_path: str) -> str:
    return (REPO_ROOT / relative_path).read_text(encoding="utf-8")


class DeploymentConfigTests(unittest.TestCase):
    def test_backend_dockerfile_publishes_dotnet_app_and_has_runtime_healthcheck(self) -> None:
        dockerfile = read_text("GalleryApp/backend/Dockerfile")

        self.assertIn("FROM mcr.microsoft.com/dotnet/sdk:9.0 AS build", dockerfile)
        self.assertIn("FROM mcr.microsoft.com/dotnet/aspnet:9.0 AS runtime", dockerfile)
        self.assertIn("dotnet publish GalleryApp/backend/GalleryApp.Api.csproj", dockerfile)
        self.assertIn("--configuration Release", dockerfile)
        self.assertIn("apt-get install -y --no-install-recommends ffmpeg curl", dockerfile)
        self.assertIn("ENV ASPNETCORE_URLS=http://0.0.0.0:5000", dockerfile)
        self.assertIn("ENV ASPNETCORE_ENVIRONMENT=Production", dockerfile)
        self.assertIn("HEALTHCHECK", dockerfile)
        self.assertIn("--start-period=60s", dockerfile)
        self.assertIn("http://localhost:5000/api/health", dockerfile)
        self.assertIn('ENTRYPOINT ["dotnet", "GalleryApp.Api.dll"]', dockerfile)

    def test_frontend_dockerfile_builds_static_assets_for_nginx(self) -> None:
        dockerfile = read_text("GalleryApp/frontend/Dockerfile")

        self.assertIn("FROM node:lts-alpine AS build", dockerfile)
        self.assertIn("RUN npm ci", dockerfile)
        self.assertIn("RUN npm run build", dockerfile)
        self.assertIn("FROM nginx:alpine AS runtime", dockerfile)
        self.assertIn("COPY --from=build /app/dist /usr/share/nginx/html", dockerfile)
        self.assertNotIn("npm run dev", dockerfile)

    def test_nginx_proxies_api_and_media_and_serves_spa(self) -> None:
        nginx_config = read_text("GalleryApp/frontend/nginx.conf")

        self.assertIn("client_max_body_size 0;", nginx_config)
        self.assertIn("proxy_pass http://gallery-backend:5000/api/;", nginx_config)
        self.assertIn("proxy_pass http://gallery-backend:5000/media/;", nginx_config)
        self.assertIn("try_files $uri $uri/ /index.html;", nginx_config)
        for header in ("Host", "X-Real-IP", "X-Forwarded-For", "X-Forwarded-Proto"):
            self.assertIn(f"proxy_set_header {header}", nginx_config)

    def test_compose_files_expose_frontend_port_and_persist_backend_app_data(self) -> None:
        build_compose = read_text("docker-compose.zima.yml")
        image_compose = read_text("docker-compose.zima.images.yml")

        for compose in (build_compose, image_compose):
            self.assertIn("gallery-backend:", compose)
            self.assertIn("gallery-frontend:", compose)
            self.assertIn("/DATA/AppData/gallery/App_Data:/app/App_Data", compose)
            self.assertIn('"8095:80"', compose)
            self.assertNotIn("run-app.py", compose)
            self.assertNotIn("npm run dev", compose)
            self.assertNotIn("dotnet run", compose)

        self.assertIn("dockerfile: GalleryApp/backend/Dockerfile", build_compose)
        self.assertIn("dockerfile: GalleryApp/frontend/Dockerfile", build_compose)
        self.assertIn("image: ghcr.io/timcixo/gallery-backend:latest", image_compose)
        self.assertIn("image: ghcr.io/timcixo/gallery-frontend:latest", image_compose)

    def test_docker_workflow_validates_pull_requests_without_publishing_images(self) -> None:
        workflow = read_text(".github/workflows/docker.yml")

        self.assertIn("pull_request:", workflow)
        self.assertIn("docker compose -f docker-compose.zima.yml config", workflow)
        self.assertIn("docker compose -f docker-compose.zima.images.yml config", workflow)
        self.assertIn("if: github.event_name == 'push' && github.ref == 'refs/heads/main'", workflow)
        self.assertIn("push: ${{ github.event_name == 'push' && github.ref == 'refs/heads/main' }}", workflow)

    def test_zimaos_docs_call_out_ghcr_image_access(self) -> None:
        docs = read_text("Docs/Deployment/ZimaOS.md")

        self.assertIn("GHCR packages must be public or otherwise accessible", docs)
        self.assertIn("log in to GHCR on the ZimaOS host", docs)


if __name__ == "__main__":
    unittest.main()
