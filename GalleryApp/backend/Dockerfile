FROM mcr.microsoft.com/dotnet/sdk:9.0 AS build
WORKDIR /src

COPY Gallery.sln ./
COPY GalleryApp/backend/GalleryApp.Api.csproj GalleryApp/backend/
RUN dotnet restore GalleryApp/backend/GalleryApp.Api.csproj

COPY GalleryApp/backend/ GalleryApp/backend/
RUN dotnet publish GalleryApp/backend/GalleryApp.Api.csproj \
    --configuration Release \
    --no-restore \
    --output /app/publish

FROM mcr.microsoft.com/dotnet/aspnet:9.0 AS runtime
WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg curl \
    && rm -rf /var/lib/apt/lists/*

ENV ASPNETCORE_URLS=http://0.0.0.0:5000
ENV ASPNETCORE_ENVIRONMENT=Production

COPY --from=build /app/publish ./

EXPOSE 5000
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD curl --fail http://localhost:5000/api/health || exit 1

ENTRYPOINT ["dotnet", "GalleryApp.Api.dll"]
