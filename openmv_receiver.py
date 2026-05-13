from pybricks.parameters import Port
from pybricks.tools import wait
from pybricks.hubs import PrimeHub
from pupremote_hub import PUPRemoteHub

hub = PrimeHub()

print("waiting for device on Port.A ...")
p = None
while p is None:
    try:
        p = PUPRemoteHub(Port.A, max_packet_size=16)
    except OSError as e:
        print("not found yet:", e)
        wait(500)

# OpenMV側の add_channel と完全一致させる
p.add_channel("det", to_hub_fmt="HHB")

ID2C = {0: "-", 1: "R", 2: "Y", 3: "B"}

def to3chars(a, b, c):
    # ディスプレイは基本3文字までが見やすい
    return ID2C.get(a, "?") + ID2C.get(b, "?") + ID2C.get(c, "?")

prev = None

while True:
    left, mid, right = p.call("det")   # HHB -> 3値で返る
    s = to3chars(left, mid, right)

    # 変化があった時だけ表示更新（ちらつき防止）
    if s != prev:
        print("L/M/R:", left, mid, right, "=>", s)
        hub.display.text(s)  # "RBY" のように表示
        prev = s

    wait(50)
