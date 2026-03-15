import requests


LUT = {
    "5670FFA6-6F08-4305-9CE5-8B0DE7C0FA5F": "Audio",
    "f4818d38-d5d7-4a11-9ae9-e35aebae4dda": "Batteries",
    "68CB18D5-1A71-4EEB-AD87-5F061E228B8F": "Cables",
    "24C51BB7-57FA-4BFA-94AC-977A056405C3": "Capacitors",
    "F8F8A486-2A07-4F29-BF85-E2EAA01E40AA": "Connectors",
    "FBF1D8E1-19BF-49C6-B980-342D09746BCF": "Crystals & Oscillators",
    "BCF4610D-A5E2-46CC-BF3D-34DAA6C996AA": "Data Converters",
    "8BABAD48-B524-4D52-9293-9E103BB56E78": "Diodes",
    "117D7245-EE4A-40D3-AD58-E855BC0DA175": "Filters",
    "672EB78B-A9A7-4F73-A4ED-CAC757AF1DED": "Fuses",
    "AAEBD436-7FF8-4AE7-9C4F-C53E832B375F": "Inductors",
    "6EBE8F4E-156C-4F0F-9001-258398410752": "Integrated Circuits",
    "15D77B2F-663E-4996-A216-E97ACBE6AB1B": "Clock&Timing",
    "16295E71-1AD2-402A-8D97-D29C97EBFDA6": "Memory",
    "1D812C24-426C-4A8E-8E4A-90DAD51594FB": "Wireless",
    "3D89B971-945B-41B7-BCAD-7D08208AFB08": "Drivers",
    "5669E14F-9758-42FA-B694-CDC3AF4FB9C7": "Power Supply",
    "789FE3E2-890F-46FD-9C64-410C67D24E8F": "Logic",
    "8CD67416-7612-4555-9A18-56A422C6651B": "Interface",
    "9CF7378F-E38A-4C38-972E-EADB17558E57": "Processors",
    "BC722BA3-308D-4D9B-AD63-B192309A37CE": "Amplifiers",
    "36FB5EE6-9E31-406A-BCF0-ED562ED2CFC8": "Interfaces",
    "B1244448-9337-46CA-9E46-42129B43AB19": "LED",
    "38066F20-3DFF-4228-BCF6-A22CB8B46D93": "Logics",
    "9DF233E5-D4A9-4D35-A385-85504207DF5A": "Mechanical",
    "9D856C55-7029-4C9C-AA95-9FB5225096FB": "Mechanicals",
    "974f8c15-ddc8-4ce8-95f2-f1fe882e704f": "Miscellaneous",
    "50AD5545-D6A4-486B-B7C3-F0C86C038802": "Optoelectronics",
    "98DDAEB3-76E0-4B67-8371-6755E21195AB": "Radio&RF",
    "EE737D24-2557-457A-8616-F6885924714A": "Relays",
    "BE30497E-DB9B-4372-9BD8-D8B836B18EBD": "Resistors",
    "991DE367-895A-4823-937F-A5811D8BAA62": "Sensors",
    "676B2E28-7A61-4C83-9E64-9D4270FC9D10": "Switches",
    "9D02F707-71CE-452C-B161-F29547086D0E": "Test Points",
    "1DE9DEA6-B373-4267-91F4-E5B532D0875E": "Transformers",
    "2613A106-1D9E-4B31-90F6-7E3C0E647E4F": "Transistors",
    "AAEFF437-912A-4D6A-A9FD-9E5D47D5230B": "Uncategorized"
}

def get_component_type(token, type_id):
    """
    Gets the component type that is assigned to the component in Altium

    :param token: alu_365_context cookie
    :param type_id: Altium component ID

    :return: str(component_type) or None if not found
    """
    headers = {
        'Authorization': f'AFSSessionID {token}',
    }

    response = requests.get(
        f'https://asp.365.altium.com/librarycomponentsapi/api/v1/components/view/{type_id}',
        #cookies=cookies,
        headers=headers,
    )

    #print(response.status_code)
    j = response.json().get("componentItem", {}).get("typeGuid")
    #print(j)
    if j:
        return LUT[j]
    else:
        return None
