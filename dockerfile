# ---------- Stage 1: builder ----------
FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /build

# Create an isolated virtualenv that we can copy to the final image
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install -r requirements.txt


# ---------- Stage 2: runtime ----------
FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# Non-root user
RUN useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin appuser

# Copy only the installed packages and the app code
COPY --from=builder /opt/venv /opt/venv
COPY --chown=10001:10001 app.py .

# Jenkins can pass these with --build-arg so the page shows the build and commit
ARG APP_VERSION=1.0.0
ARG BUILD_NUMBER=local
ARG GIT_COMMIT=none
ENV APP_VERSION=$APP_VERSION BUILD_NUMBER=$BUILD_NUMBER GIT_COMMIT=$GIT_COMMIT

USER 10001
EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--threads", "4", "app:app"]