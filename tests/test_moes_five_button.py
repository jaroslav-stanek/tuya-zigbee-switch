import pytest
from client import StubProc
from tests.conftest import Device

FIVE = ("vaq2bfcu;MS33-5;SB6u;RB5;ID3i;SC1u;RB4;ID7i;SC4u;RD2;IC0i;"
        "SB7u;IA0i;SB1u;IA1i;M;")
BUTTONS = ["B6", "C1", "C4", "B7", "B1"]
RELAYS = ["B5", "B4", "D2"]


def test_every_button_and_relay():
    with StubProc(device_config=FIVE) as proc:
        d = Device(proc)
        for i in range(5):
            before = [d.get_gpio(r, refresh=True) for r in RELAYS]
            d.click_button(BUTTONS[i])
            after = [d.get_gpio(r, refresh=True) for r in RELAYS]
            changed = [k for k in range(3) if before[k] != after[k]]
            assert changed == ([i] if i < 3 else []), (i, changed)


def test_sixth_switch_is_ignored_not_overflowed():
    six = FIVE.replace("SB1u;IA1i;", "SB1u;IA1i;SD4u;")
    with StubProc(device_config=six) as proc:
        d = Device(proc)
        d.click_button("B6")
