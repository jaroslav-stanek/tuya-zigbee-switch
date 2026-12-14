"""Indicator LED of buttons without a relay can be set from Zigbee (attr 0xff06)."""
from client import StubProc
from tests.conftest import Device
from tests.zcl_consts import (
    ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_INDICATOR_STATE as LED_STATE,
    ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG as CFG,
)

SIX = ("vaq2bfcu;MS33-6;SB6u;RB5;ID3i;SC1u;RB4;ID7i;SC4u;RD2;IC0i;"
       "SB7u;IA0i;SB1u;IA1i;SD4u;IC2i;M;")
# Buttons 4..6 (endpoints 4, 5, 6) have no relay: LEDs A0, A1, C2 (active low)


def advance(d, ms, step=25):
    """The stub runs one expired task per step, so advance in small steps."""
    for _ in range(ms // step):
        d.step_time(step)


def led_lit(d, pin):
    return not d.get_gpio(pin, refresh=True)  # 'i' = inverted, low = lit


def test_state_attribute_drives_led_of_detached_button():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        assert not led_lit(d, "A0")
        d.write_zigbee_attr(4, CFG, LED_STATE, 1)
        assert led_lit(d, "A0")
        assert not led_lit(d, "A1") and not led_lit(d, "C2")  # others untouched
        d.write_zigbee_attr(4, CFG, LED_STATE, 0)
        assert not led_lit(d, "A0")
        d.write_zigbee_attr(6, CFG, LED_STATE, 1)
        assert led_lit(d, "C2")


def test_state_attribute_does_not_touch_relay_led():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        before = led_lit(d, "D3")
        d.write_zigbee_attr(1, CFG, LED_STATE, 1)  # button 1 drives a real relay
        assert led_lit(d, "D3") == before


def test_flash_returns_to_off_when_state_is_off():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        d.click_button("B7")
        advance(d, 100)
        assert led_lit(d, "A0")         # first flash on
        advance(d, 1400)
        assert not led_lit(d, "A0")     # back to off


def test_flash_returns_to_on_when_state_is_on():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        d.write_zigbee_attr(4, CFG, LED_STATE, 1)
        d.click_button("B7")
        advance(d, 250)
        assert not led_lit(d, "A0")     # dark gap of the flash
        # 3 flashes end at 1050 ms. Check right after, before any network
        # status event (which re-applies the state anyway) can hide a bug.
        advance(d, 1250)
        assert led_lit(d, "A0")         # back to on


def test_new_state_cancels_a_running_flash():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        d.click_button("B7")
        advance(d, 100)
        d.write_zigbee_attr(4, CFG, LED_STATE, 0)
        advance(d, 3000)
        assert not led_lit(d, "A0")
