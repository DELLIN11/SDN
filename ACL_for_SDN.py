import requests
from requests.auth import HTTPBasicAuth

# Всё в контейнере, доступ к которому идёт через порт хоста 
ONOS_IP = '127.0.0.1'
ONOS_PORT = 8181

# Стандртная учётка для ONOS
USER = 'onos'
PASSWORD = 'rocks'

# curl -u onos:rocks http://127.0.0.1:8181/onos/v1/devices
# там нужно будет найти 2 deviceID свичей, на которые пересылаются правила
DEVICES = ['of:0000000000000001', 'of:0000000000000002']  # s1 и s2

# Само правило для таблицы потоков оформляется в виде словарика (аля JSON от мира Python)
FLOW = {
    "priority": 40000,
    "timeout": 0,
    "isPermanent": True,
    "treatment": {},
    "selector": {"criteria":[
        {"type":"ETH_TYPE", "ethType":"0x0800"},
        {"type":"IPV4_SRC", "ip":"10.0.2.0/24"},
        {"type":"IPV4_DST", "ip":"10.0.1.0/24"}
    ]}
}

for device in DEVICES:
    url = f"http://{ONOS_IP}:{ONOS_PORT}/onos/v1/flows/{device}"
    r = requests.post(url, auth=HTTPBasicAuth(USER, PASSWORD), json=FLOW)
    print(device, r.status_code, r.text)
