from dotenv import load_dotenv, set_key
import os
import json
import csv

from login import *
from get_project_list import *
from get_BOM import *

dotenv_path = ".env"
load_dotenv(dotenv_path)
alu_365_context = os.getenv("alu_365_context")

BOM_list_names = [
    'QUTMS ACM',
    'QUTMS ASSI Brake Light',
    'QUTMS-BMU', 'QUTMS BSPD', 'QUTMS BSPD Pedal Sensor',
    'QUTMS QEV5 Cell Interface Left -', 'QUTMS QEV5 Cell Interface Right',
    'CMU QEV4 RevB',
    'QEV5 CMU Breakout Board',
    'QUTMS Dash LED Board', 'QUTMS Discharge Board', 'Mega VCU', 'QUTMS Shutdown Board', 'QUTMS TSAL Control',
    'TSAL LED Board', 'QUTMS TSMP Resistors'
]

csv_header = ["Name", "Description", "Manufacturer Part Number", "Type", "Quantity"]
csv_path = "./BOM/"

if __name__ == "__main__":
    if not alu_365_context:
        cookies = login()

        alu_365_context = None
        for cookie in cookies:
            if cookie.name == "ALU_365_CONTEXT":
                alu_365_context = cookie.value.split('|')[0]
                break
        if not alu_365_context:
            print("ALU_365_CONTEXT not found\nFatal error")
            exit(-1)

        # print(alu_365_context)
        set_key(dotenv_path, "alu_365_context", alu_365_context)
        print("Session cookie saved to .env")
    else:
        print("alu_365_context found")

    # print(alu_365_context)
    board_dict = get_project_list(alu_365_context)
    print(f"Fetching BOM for {len(BOM_list_names)} boards")
    for board_name in BOM_list_names:
        if board_name not in board_dict.keys():
            print(f"Board {board_name} not in project list")
            continue
        board_id = board_dict[board_name]
        print(f"Getting BOM for {board_name}")
        board_BOM = get_BOM(alu_365_context, board_id)
        #print(board_BOM)
        with open(f"{csv_path}{board_name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(csv_header)
            writer.writerows(board_BOM)
            print(f"Saved to {csv_path}{board_name}.csv")
