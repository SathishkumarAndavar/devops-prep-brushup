# Containers: core interview question

## Q304. What is the difference between a container image and a running container?

**Answer**

An image is an immutable, versioned template made of filesystem layers and metadata. A container is an isolated runtime instance created from an image, with its own process configuration and writable layer. Promote images by digest, keep persistent data outside the writable layer, run as a non-root user where practical, and rebuild rather than patching a live container.

**Reference:** [Docker: What is an image?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/).

## Q349. How does a multi-stage Dockerfile make a production image smaller?

**Answer**

Build and test in one stage, then copy only the runtime artifacts into a clean final stage. For example:

```dockerfile
FROM node:22-alpine AS build
WORKDIR /src
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine AS runtime
COPY --from=build /src/dist /usr/share/nginx/html
```

The runtime image does not need the compiler, package manager cache, or source tree. Pin trusted base images, use a `.dockerignore`, avoid copying credentials into build context, and verify that the final stage contains everything needed at runtime.

**Reference:** [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/).

## Q363. What is the difference between Dockerfile `RUN`, `CMD`, and `ENTRYPOINT`?

**Answer**

`RUN` executes while building the image and contributes a filesystem layer. `ENTRYPOINT` defines the executable used when a container starts; `CMD` supplies its default command or arguments and can be overridden at runtime. With an exec-form entrypoint, arguments passed to `docker run` replace the `CMD` defaults and are appended to the entrypoint.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
ENTRYPOINT ["python", "-m", "app"]
CMD ["--port", "8080"]
```

Use exec form so the application receives signals directly as PID 1 (or use a small init process when needed). Do not put runtime secrets into `RUN` arguments or image layers.

**Reference:** [Dockerfile reference](https://docs.docker.com/reference/dockerfile/).
