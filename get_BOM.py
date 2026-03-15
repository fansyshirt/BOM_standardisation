import requests
from collections import Counter

from get_component_type import *


def get_BOM(token, board_id):
    """
    Gets the bill of materials for a specific board

    :param token: alu_365_context cookie
    :param board_id: Altium board ID

    :return: list[list[str, str, str, str, int]]: Each inner list has the structure
        [name, description, mpn, type, qty].
    """
    headers = {
        'X-Auth': token,
    }

    params = {
        'skipLiveData': 'true',
    }

    response = requests.get(
        f'https://asp.365.altium.com/viewer/api/design/bom/{board_id}',
        params=params,
        headers=headers,
    )
    #print(response.status_code)
    #print(len(response.text))
    # print(response.headers)
    # print(response.cookies)
    #import json
    #with open(f"out.txt", "w", encoding="utf-8") as f:
    #    f.write(json.dumps(response.json(), indent=4))
    #print(json.dumps(response.json(), indent=4))
    components = response.json()["systemBom"]["items"]
    #print(len(components))
    #print(json.dumps(components, indent=4))
    counter = Counter()
    for component in components:
        mpn = (component.get("manufacturers") or [{}])[0].get("mpn")  # component["manufacturers"][0]["mpn"] if exists, otherwise None
        component_id = component.get("revisionGuid")
        key = (component["comment"], component["description"], component_id, mpn)
        #print(key)
        counter[key] += 1

    print(f"Board has {len(counter.items())} unique components and {len(components)} total")
    BOM = []
    i = 0
    for (name, description, component_id, mpn), qty in counter.items():
        if component_id:
            component_type = get_component_type(token, component_id)
        else:
            component_type = None
        component_list = [name, description, mpn, component_type, qty]
        BOM.append(component_list)
        #print(component_list)
        i += 1
        if i % 10 == 0:
            print(f"Fetched {i} components")

    return BOM

