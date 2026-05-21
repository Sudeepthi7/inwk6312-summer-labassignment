import logging
import requests
from requests.auth import HTTPBasicAuth
import json
import yaml

logging.basicConfig(
    level=logging.INFO,
    format='%(name)s - %(levelname)s - %(message)s'
)

USER = "student"
PASS = "Meilab123"

headers = {
    'Accept': 'application/vnd.yang.data+json',
    'Content-Type': 'application/vnd.yang.data+json'
}

# Load YAML file
with open("routers.yaml", "r") as file:
    config = yaml.safe_load(file)

# Loop through routers
for router_name, router_data in config["routers"].items():

    HOST = router_data["management_ip"]

    BASE_URL = f"http://{HOST}/restconf/api/running/interfaces/interface/"

    logging.info(f"Connecting to {router_name} ({HOST})")

    # Loop through interfaces
    for interface_name, interface_data in router_data["interfaces"].items():

        url = BASE_URL + interface_name

        data = {
            "ietf-interfaces:interface": {
                "name": interface_name,
                "description": f"Configured on {router_name} using RESTCONF",
                "type": "iana-if-type:ethernetCsmacd",
                "enabled": "true",

                "ietf-ip:ipv4": {
                    "address": [
                        {
                            "ip": interface_data["ip"],
                            "netmask": interface_data["netmask"]
                        }
                    ]
                },

                "ietf-ip:ipv6": {}
            }
        }

        response = requests.put(
            url,
            auth=HTTPBasicAuth(USER, PASS),
            headers=headers,
            data=json.dumps(data)
        )

        if response.status_code == 204:
            logging.info(
                f"{router_name} {interface_name} configured successfully"
            )

        else:
            logging.error(
                f"Error configuring {router_name} {interface_name}"
            )

            print(response.text)
