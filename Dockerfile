FROM python:3.8 AS build-env

RUN apt update && apt upgrade -y

WORKDIR /config-service

COPY ./poetry.lock /config-service/poetry.lock

COPY ./pyproject.toml /config-service/pyproject.toml

COPY ./alembic.ini /config-service/alembic.ini

RUN curl -sSL https://raw.githubusercontent.com/python-poetry/poetry/master/get-poetry.py | python -

RUN ~/.poetry/bin/poetry install --no-dev

COPY ./app /config-service/app


# Install Dependencies and copy tests
FROM build-env AS test-env

RUN ~/.poetry/bin/poetry install

COPY ./tests /config-service/tests

CMD ["/root/.poetry/bin/poetry", "run", "test"]


# Run production image
FROM build-env AS prod-env

RUN ~/.poetry/bin/poetry run setup-db

CMD ["/root/.poetry/bin/poetry", "run", "uvicorn", "app.main:app", "--proxy-headers", "--host", "0.0.0.0", "--port", "80"]