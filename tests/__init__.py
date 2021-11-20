import pytest

# enable rewritten assertions for BaseTestEndpoint subclasses
pytest.register_assert_rewrite('tests.api.endpoint')
