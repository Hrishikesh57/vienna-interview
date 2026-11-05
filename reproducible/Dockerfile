FROM docker.io/library/python:3.14-slim-bookworm
ENV MPLBACKEND=Agg PYTHONUNBUFFERED=1 MPLCONFIGDIR=/tmp/matplotlib OPENBLAS_NUM_THREADS=1
WORKDIR /app
COPY requirements-lock.txt .
RUN python -m pip install --no-cache-dir -r requirements-lock.txt
COPY pyproject.toml ./
COPY src ./src
COPY tests ./tests
RUN python -m pip install --no-deps --no-build-isolation . && python -m pytest -q
RUN mkdir /output && chmod 1777 /output
USER 65532:65532
ENTRYPOINT ["python", "-m", "superradiant_laser.main"]
CMD ["--output", "/output/demo"]
