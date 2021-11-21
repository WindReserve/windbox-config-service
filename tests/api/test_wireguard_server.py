from app.models.models_wireguard import WireguardServerConfig
from tests.api.endpoint import BaseTestEndpoint


class TestWireguardServer(BaseTestEndpoint):
    create_data = {
        "organisation_id": 1,
        "wireguard_ip": "10.20.15.1",
        "wireguard_endpoint": "vpn.example.com:51820"
    }

    update_data = {
        "organisation_id": 1,
        "wireguard_ip": "10.20.10.1",
        "wireguard_endpoint": "vpn.example.de:51820"
    }

    endpoint = "/wireguard-server"
    create_obj_cls = WireguardServerConfig
