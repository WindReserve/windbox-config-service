"""Test data for the wireguard client endpoint and relations"""

# from typing import Dict, List, Tuple


initial_entries = [
    {
        # WireguardServerConfig
        "organisation_id": 1,
        "wireguard_ip": "10.0.0.0",
        "wireguard_endpoint": "vpn.example.com:15820"
    },
    {
        # WireguardClientConfig
        "ip_address": "10.0.0.1",
        "windbox_id": 1,
        "wg_server_config_id": 1
    },
    {
        # WireguardNatRule
        "source_address": "10.0.1.0/24",
        "destination_address": "192.168.178.15",
        "wg_client_config_id": 1
    },
    {
        # WireguardClientSubnet
        "wg_client_config_id": 1
    },
    {
        # WindparSubnetClient
        "name": "trubine-control",
        "wg_client_config_id": 1
    }
]


# Maybe turn test data into instances
# # Would increase points of failure in the tests...
# class EndpointTestData:
#     initial_entries: List[Dict]
#     create_params: List[Tuple]
#     read_params: List[Tuple]
#     list_params: List[Tuple]
#     update_params: List[Tuple]
#     delete_params: List[Tuple]


# wg_server_config_data = EndpointTestData(
#     initial_entries=[{
#         # WireguardServerConfig
#         "organisation_id": 1,
#         "wireguard_ip": "10.0.0.0",
#         "wireguard_endpoint": "vpn.example.com:15820"
#     }],
#     create_params=[]
# )
