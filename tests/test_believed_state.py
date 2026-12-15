"""toggle_smart_sync on a button without a relay: explicit On/Off from the believed state
(the indicator value, written by HA, flipped by the button) instead of a Toggle."""
import time

from client import StubProc
from tests.conftest import Device
from tests.zcl_consts import (
    ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_INDICATOR_STATE as LED_STATE,
    ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG as CFG,
    ZCL_CMD_LEVEL_MOVE_TO_LEVEL_WITH_ON_OFF,
    ZCL_CMD_ONOFF_OFF,
    ZCL_CMD_ONOFF_ON,
    ZCL_CMD_ONOFF_TOGGLE,
    ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT,
    ZCL_ONOFF_CONFIGURATION_RELAY_MODE_DETACHED,
    ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SMART_SYNC,
    ZCL_ONOFF_CONFIGURATION_SWITCH_TYPE_MOMENTARY,
)

SIX = ("vaq2bfcu;MS33-6;SB6u;RB5;ID3i;SC1u;RB4;ID7i;SC4u;RD2;IC0i;"
       "SB7u;IA0i;SB1u;IA1i;SD4u;IC2i;M;")
EP = 4       # first button without a relay
PIN = "B7"   # its button, LED A0 (active low)
CMDS = (ZCL_CMD_ONOFF_ON, ZCL_CMD_ONOFF_OFF, ZCL_CMD_ONOFF_TOGGLE,
        ZCL_CMD_LEVEL_MOVE_TO_LEVEL_WITH_ON_OFF)


def setup(d: Device) -> None:
    d.zcl_switch_mode_set(EP, ZCL_ONOFF_CONFIGURATION_SWITCH_TYPE_MOMENTARY)
    d.zcl_switch_relay_mode_set(EP, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_DETACHED)
    d.zcl_switch_binding_mode_set(EP, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT)
    d.zcl_switch_actions_set(EP, ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SMART_SYNC)
    d.clear_events()


def sent(d: Device) -> list[int]:
    time.sleep(0.3)  # the stub reports its events asynchronously
    return [c.cmd for c in d.zcl_list_cmds(endpoint=EP) if c.cmd in CMDS]


def belief(d: Device) -> str:
    return d.read_zigbee_attr(EP, CFG, LED_STATE)


def led_lit(d: Device) -> bool:
    return not d.get_gpio("A0", refresh=True)


def test_press_sends_explicit_on_then_off_and_flips_belief_and_led():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        setup(d)
        assert belief(d) == "0"
        d.click_button(PIN)
        d.step_time(600)
        assert sent(d) == [ZCL_CMD_ONOFF_ON]
        assert belief(d) == "1" and led_lit(d)
        d.click_button(PIN)
        d.step_time(600)
        assert sent(d) == [ZCL_CMD_ONOFF_ON, ZCL_CMD_ONOFF_OFF]
        assert belief(d) == "0" and not led_lit(d)


def test_mixed_state_belief_on_gives_off_never_toggle():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        setup(d)
        d.write_zigbee_attr(EP, CFG, LED_STATE, 1)  # HA: something in the room is on
        d.click_button(PIN)
        d.step_time(600)
        assert sent(d) == [ZCL_CMD_ONOFF_OFF]


def test_double_click_ends_with_off_and_belief_off():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        setup(d)
        d.click_button(PIN)
        d.step_time(50)
        d.click_button(PIN)
        d.step_time(600)
        assert sent(d) == [ZCL_CMD_ONOFF_ON, ZCL_CMD_ONOFF_OFF]
        assert belief(d) == "0"


def test_triple_click_ends_bright_and_belief_on():
    with StubProc(device_config=SIX) as proc:
        d = Device(proc)
        setup(d)
        for _ in range(3):
            d.click_button(PIN)
            d.step_time(50)
        d.step_time(600)
        assert sent(d) == [ZCL_CMD_ONOFF_ON, ZCL_CMD_LEVEL_MOVE_TO_LEVEL_WITH_ON_OFF]
        assert belief(d) == "1"
