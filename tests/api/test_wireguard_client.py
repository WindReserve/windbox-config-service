from app.models.models_wireguard import WireguardClientConfig
from tests.api.endpoint import BaseTestEndpoint


class TestWireguardClient(BaseTestEndpoint):
    create_data = {
        "ip_address": "198.51.100.42",
        "allowed_ips": [
            "198.51.100.0/24"
        ],
        "nat_rules": [],
        "windbox_id": 1,
    }
    update_data = {
        "ip_address": "198.51.100.45",
        "allowed_ips": [
            "198.51.100.1/32"
        ],
        "windbox_id": 2,
        "nat_rules": [],
        "id": 1
    }
    endpoint = "/wireguard-client"
    create_obj_cls = WireguardClientConfig
