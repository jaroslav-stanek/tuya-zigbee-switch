from client import StubProc
from tests.conftest import Device
from tests.zcl_consts import (
    ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_LONG_PRESS_DUR as DUR,
    ZCL_ATTR_START_UP_ONOFF as START,
    ZCL_CLUSTER_ON_OFF,
    ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG as CFG,
)

SIX = ("vaq2bfcu;MS33-6;SB6u;RB5;ID3i;SC1u;RB4;ID7i;SC4u;RD2;IC0i;"
       "SB7u;IA0i;SB1u;IA1i;SD4u;IC2i;M;")
BUTTONS = ["B6", "C1", "C4", "B7", "B1", "D4"]
RELAYS = ["B5", "B4", "D2"]


def test_every_button_and_relay():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        for i in range(6):
            before = [d.get_gpio(r, refresh=True) for r in RELAYS]
            d.click_button(BUTTONS[i])
            after = [d.get_gpio(r, refresh=True) for r in RELAYS]
            changed = [k for k in range(3) if before[k] != after[k]]
            assert changed == ([i] if i < 3 else []), (i, changed)


def test_seventh_switch_is_ignored_not_overflowed():
    seven = SIX.replace("SD4u;IC2i;", "SD4u;IC2i;SA0u;")
    with StubProc(device_config=seven) as proc:
        d = Device(proc)
        d.click_button("B6")


def test_sixth_switch_settings_do_not_overwrite_relay_settings():
    """Switch 6 has its own storage slot and survives a restart."""
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        d.write_zigbee_attr(7, ZCL_CLUSTER_ON_OFF, START, 1)  # relay 1 (ep 7)
        d.write_zigbee_attr(6, CFG, DUR, 1500)                # switch 6 (ep 6)
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        assert d.read_zigbee_attr(6, CFG, DUR) == "1500"
        assert d.read_zigbee_attr(7, ZCL_CLUSTER_ON_OFF, START) == "1"
