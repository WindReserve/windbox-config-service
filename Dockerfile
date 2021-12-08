FROM python:3.8 AS build-env

RUN apt update && apt upgrade -y && apt install netcat -y

WORKDIR /config-service

COPY ./poetry.lock /config-service/poetry.lock

COPY ./pyproject.toml /config-service/pyproject.toml

COPY ./alembic.ini /config-service/alembic.ini

COPY ./entrypoint.sh /config-service/entrypoint.sh

RUN chmod +x /config-service/entrypoint.sh

RUN curl -sSL https://raw.githubusercontent.com/python-poetry/poetry/master/get-poetry.py | python -

RUN ~/.poetry/bin/poetry install --no-dev

COPY ./app /config-service/app


# Install Dependencies and copy tests
FROM build-env AS test-env

RUN ~/.poetry/bin/poetry install

COPY ./tests /config-service/tests

ENTRYPOINT [ "/config-service/entrypoint.sh" ]

CMD ["/root/.poetry/bin/poetry", "run", "ci"]


# Run production image
FROM build-env AS prod-env

ENTRYPOINT [ "/config-service/entrypoint.sh" ]

CMD ["/root/.poetry/bin/poetry", "run", "uvicorn", "app.main:app", "--proxy-headers", "--host", "0.0.0.0", "--port", "80"]