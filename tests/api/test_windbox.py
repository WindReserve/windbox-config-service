from app.models.models_windbox import Windbox
from tests.api.endpoint import BaseTestEndpoint
from tests.data import windbox
import pytest
class TestWindbox(BaseTestEndpoint):
    create_data = {"hostname": "windbox01.windreserve.de"}
    update_data = {"hostname": "windbox02.windreserve.de"}
    endpoint = "/windbox"
    create_obj_cls = Windbox
    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({"hostname": "windbox01.windreserve.de"}, {
                "http": 200
            }),
            ({"hostnme": "windbox01.windreserve.de"}, {
                "http": 422
            })
        ]
    )
    def test__create(self, client, db, test_input, expected):
        return super().test__create(client, db, test_input, expected)

    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({"hostname": "windbox01.windreserve.de"}, {
                "http": 200,
                "len": 1
            })
        ]
    )
    def test__list(self, client, create_obj, test_input, expected):
        return super().test__list(client, create_obj, test_input, expected)

    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({"hostname": "windbox01.windreserve.de"}, {
                "http": 200,
            })
        ]
    )
    def test__read(self, client, create_obj, test_input, expected):
        return super().test__read(client, create_obj, test_input, expected)
