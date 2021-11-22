#!/bin/sh

PATH=$PATH:/root/.poetry/bin

if [ "$DATABASE" = "postgres" ]; then
    echo "\nWaiting for postgres..."

    while ! nc -z $DATABASE_HOST $DATABASE_PORT; do
      sleep 0.1
    done

    echo "\nPostgreSQL started"
fi

poetry run setup-db

exec "$@"