import requests


def get_project_list(token):
    """
    Returns the list of all PCB projects in the workspace and their associated board ID

    :param token: alu_365_context cookie

    :return: dict{name: id}
    """
    headers = {
        'Authorization': f'AFSSessionID {token}',
        'Accept': 'application/json, text/plain, */*',
    }

    json_data = {
        'query': '',
        'orderBy': 'modified',
        'order': 'desc',
        'page': 0,
        'pageSize': 150,
        "types": ["PcbProject"],
    }

    response = requests.post(
        'https://queensland-university-of-technology-15.365.altium.com/svc/explorer/api/v1/search',
        headers=headers,
        json=json_data,
    )

    #print(response.status_code)
    #print(response.text)
    #print(response.headers)
    #print(response.cookies)
    #pretty_json = json.dumps(response.json(), indent=4)
    #print(pretty_json)

    j = response.json()
    print(f'Total PCB projects on drive: {j["totalEntities"]}')
    board_dict = {}
    for board in j["entities"]:
        board_dict[board["name"]] = board["id"]

    return board_dict

