# docnode im Firmenbetrieb als Container. Bauen aus dem Hauptordner des Repositorys:
#   docker build -f paket/Dockerfile -t docnode:0.1.0 .
# Anleitung: docs/docker.md
FROM ubuntu:24.04

# MIT_MODELL=0 baut ohne BGE-M3 und PyTorch (nur für Tests mit --einbetter hash oder keiner).
ARG MIT_MODELL=1
# PyTorch ohne Grafikkarten-Bibliotheken, das spart mehrere GB.
ARG TORCH_INDEX=https://download.pytorch.org/whl/cpu

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        python3 python3-venv ca-certificates \
        tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng ghostscript \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/venv
ENV PATH=/opt/venv/bin:$PATH

WORKDIR /opt/docnode
COPY pyproject.toml ./
COPY src ./src
RUN if [ "$MIT_MODELL" = "1" ]; then \
        pip install torch --index-url "$TORCH_INDEX" && pip install ".[dienst,domaene,modell]"; \
    else \
        pip install ".[dienst,domaene]"; \
    fi

# Der Dienst läuft ohne Verwaltungsrechte. Schreiben darf er nur in /index und /modelle.
RUN useradd --uid 10001 --user-group --no-create-home --home-dir /tmp docnode \
    && mkdir -p /daten /einstellungen /index /modelle \
    && chown docnode:docnode /index /modelle
USER docnode
WORKDIR /index

# Tesseract-Prozesse sollen sich nicht gegenseitig blockieren.
ENV OMP_THREAD_LIMIT=1 \
    HF_HOME=/tmp/hf \
    HOME=/tmp

VOLUME ["/index", "/modelle"]
EXPOSE 8443

ENTRYPOINT ["docnode"]
CMD ["dienst", "--db", "/index/dienst.db", "--modell", "/modelle/bge-m3", "--ordner", "/daten", \
     "--kein-browser", "--firmenbetrieb", "/einstellungen/docnode.toml"]
