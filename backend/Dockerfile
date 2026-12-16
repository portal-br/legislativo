# syntax=docker/dockerfile:1
ARG PYTHON_VERSION=undefined
FROM plone/server-builder:uv-${PYTHON_VERSION} AS builder

# The image builds from the root of the repository (`docker build . -f
# backend/Dockerfile`): the backend project installs the add-on from packages/
# through a path source, so the add-on is copied next to the project.
COPY packages/portalbrasil.legislativo /src/packages/portalbrasil.legislativo
COPY backend /src/backend
WORKDIR /src/backend

# Install project dependencies and the add-on, based on uv.lock and pyproject.toml
# We expect pyproject.toml to have an entry cointainer inside [dependency-groups]
RUN --mount=type=cache,target=/root/.cache \
    uv sync \
        --locked \
        --no-dev \
        --no-group test \
        --no-group docs \
        --group container \
        --no-editable

# Move skeleton files to /app
RUN <<EOT
    set -e
    mv /app_skeleton/* /app
    rm -Rf /app_skeleton
    chmod +x /app/docker-entrypoint.sh
    mv scripts/default.json /app/scripts/default.json
    mv scripts/create_site.py /app/scripts/create_site.py
EOT

# Compile translation files
RUN <<EOT
    /app/bin/python /compile_mo.py
EOT

FROM plone/server-prod-config:uv-${PYTHON_VERSION}

LABEL maintainer="PloneGov-BR <gov@plone.org.br>" \
      org.label-schema.name="legislativo-backend" \
      org.label-schema.description="PortalBrasil: Legislativo backend image." \
      org.label-schema.vendor="PloneGov-BR"

ENV ALLOWED_DISTRIBUTIONS=portalmodelo

# Copy the pre-built `/app` directory to the runtime container
# and change the ownership to user app and group app in one step.
COPY --from=builder --chown=500:500 /app /app

RUN <<EOT
    ln -s /data /app/var
    chown -R 500:500 /data
EOT
