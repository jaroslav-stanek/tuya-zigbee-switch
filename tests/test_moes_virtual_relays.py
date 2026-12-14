from client import StubProc
from tests.conftest import Device
from tests.zcl_consts import ZCL_ATTR_START_UP_ONOFF as START, ZCL_CLUSTER_ON_OFF

# 6 buttons, 3 real relays and 3 virtual relays ("R--" has no pin)
CFG = ("vaq2bfcu;MS33-6V;SB6u;RB5;ID3i;SC1u;RB4;ID7i;SC4u;RD2;IC0i;"
       "SB7u;R--;IA0i;SB1u;R--;IA1i;SD4u;R--;IC2i;M;")
BUTTONS = ["B6", "C1", "C4", "B7", "B1", "D4"]
RELAYS = ["B5", "B4", "D2"]
LEDS = ["D3", "D7", "C0", "A0", "A1", "C2"]  # follow relays 0..5


def test_real_relays_and_virtual_relay_leds():
    with StubProc(device_config=CFG) as proc:
        d = Device(proc)
        for i in range(6):
            relays = [d.get_gpio(r, refresh=True) for r in RELAYS]
            leds = [d.get_gpio(l, refresh=True) for l in LEDS]
            d.click_button(BUTTONS[i])
            relays2 = [d.get_gpio(r, refresh=True) for r in RELAYS]
            leds2 = [d.get_gpio(l, refresh=True) for l in LEDS]
            assert [k for k in range(3) if relays[k] != relays2[k]] == \
                ([i] if i < 3 else []), i
            assert [k for k in range(6) if leds[k] != leds2[k]] == [i], i


def test_endpoints_and_storage_slots_of_extra_relays():
    # endpoints: switches 1-6, relays 7-12; relay 6 (endpoint 12) must have its
    # own storage slot and survive a restart without touching relay 1.
    with StubProc(device_config=CFG) as proc:
        d = Device(proc)
        d.write_zigbee_attr(7, ZCL_CLUSTER_ON_OFF, START, 1)
        d.write_zigbee_attr(12, ZCL_CLUSTER_ON_OFF, START, 2)
    with StubProc(device_config=CFG) as proc:
        d = Device(proc)
        assert d.read_zigbee_attr(7, ZCL_CLUSTER_ON_OFF, START) == "1"
        assert d.read_zigbee_attr(12, ZCL_CLUSTER_ON_OFF, START) == "2"
