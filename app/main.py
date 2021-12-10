def create_app():
    """Create FastAPI app instance"""
    from fastapi import FastAPI, Depends
    from fastapi.middleware.cors import CORSMiddleware
    from app.dependencies import get_current_user
    from app.routers import windbox, wireguard

    app = FastAPI(dependencies=[Depends(get_current_user)])

    # TODO: get allowed origins from settings
    origins = [
        "https://config-service.windreserve.de",
        "https://windportal.windreserve.de",
        "http://localhost:8081"
    ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(wireguard.get_wireguard_client_router())
    app.include_router(wireguard.get_wireguard_server_router())
    app.include_router(windbox.router)

    @app.get("/")
    def read_root():
        return {"Wind": "Box"}

    return app


app = create_app()

"""
Functions for poetry scripts
Run with poetry run <script_name>
Defined scripts can be found in `pyproject.toml`
"""


def run():
    """ Runs the FastAPI app for development using uvicorn"""
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)


def get_alembic_config():
    import os

    from alembic.config import Config

    alembic_cfg = Config(f"{os.getcwd()}/alembic.ini")

    return alembic_cfg


def setup_db():
    """Setup or update the database using alembic"""
    from alembic import command

    alembic_cfg = get_alembic_config()
    command.upgrade(alembic_cfg, "head")


def make_db_migrations():
    """Autogenerate db migrations using alembic"""
    import argparse

    from alembic import command

    parser = argparse.ArgumentParser(description='Autogenerate db migrations.')
    parser.add_argument('--message', dest='message', default="!",
                        help='Add a migration message')

    args = parser.parse_args()

    alembic_cfg = get_alembic_config()
    # message = "Generating migrations"
    command.revision(alembic_cfg, autogenerate=True, message=args.message)


def test():
    """Run tests using pytest"""
    import subprocess
    subprocess.call(["pytest", "tests/"])


def test_ci():
    """Run tests using pytest"""
    import subprocess
    subprocess.call(["pytest",
                    "tests/",
                     "--cov",
                     "app/",
                     "--junit-xml=./tests/results.xml",
                     "--cov-fail-under=80",
                     "--cov-report=xml:./tests/coverage.xml",
                     "--cov-branch"])

    with open('./tests/coverage.xml', 'r') as file:
        data = file.read()

        data = data.replace('filename="', 'filename="app/')

    with open('./tests/coverage.xml', 'w') as file:
        file.write(data)


def lint():
    """Lint code using flake8"""
    import subprocess
    subprocess.call(["flake8", "app", "tests"])


def isort():
    """Sort imports using isort"""
    import subprocess
    subprocess.call(["isort", "app", "tests"])


def autopep8():
    """Format code using autopep8"""
    import subprocess
    subprocess.call([
        "autopep8",
        "--in-place",
        "--aggressive",
        "--aggressive",
        "--recursive",
        "app",
        "tests"
    ])


def format():
    """Format code using both isort and autopep8"""
    isort()
    autopep8()


def check_isort():
    """Check if imports are sorted correctly"""
    import subprocess
    subprocess.call(["isort", "app", "tests", "--check"])


def ci():
    """Run style guide checks and tests combined for CI"""
    check_isort()
    lint()
    test_ci()
