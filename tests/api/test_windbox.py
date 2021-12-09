from app.models.models_windbox import Windbox
from tests.api.endpoint import BaseTestEndpoint
from tests.data import windbox
import pytest
class TestWindbox(BaseTestEndpoint):
    create_data = {"hostname": "windbox01.windreserve.de"}
    update_data = {"hostname": "windbox02.windreserve.de"}
    endpoint = "/windbox"
    create_obj_cls = Windbox
    init_data = [
        (Windbox, windbox.initial_entries[0])
    ]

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
