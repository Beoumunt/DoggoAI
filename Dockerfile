FROM ghcr.io/astral-sh/uv:0.13-python3.14-trixie-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    HF_HOME=/home/app/.cache/huggingface

RUN apt-get update \
    && apt-get install -y --no-install-recommends libgomp1 ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 10001 app

WORKDIR /app

COPY pyproject.toml uv.lock README.md ./

RUN uv export --locked --no-dev --no-emit-project --no-hashes \
        > /tmp/constraints.txt \
    && uv pip install --system --no-cache --torch-backend=cpu \
        -r pyproject.toml -c /tmp/constraints.txt

RUN mkdir -p /app/src/model \
    && chown app /app/src/model

USER app

RUN hf download wesleyacheng/dog-breeds-multiclass-image-classification-with-vit \
    config.json preprocessor_config.json model.safetensors \
    --revision 160ee8611d7974c550bbaaa108378fbe8be9ef9c \
    --local-dir /app/src/model

COPY src/projekt/ ./src/projekt/

EXPOSE 8501

CMD ["python", "-m", "streamlit", "run", "src/projekt/main.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]