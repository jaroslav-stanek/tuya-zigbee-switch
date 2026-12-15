import time

import pytest

from tests.conftest import Device, RelayButtonPair
from tests.zcl_consts import (
    ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_LEVEL_MOVE_RATE,
    ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_LONG_PRESS_DUR,
    ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_RELAY_INDEX,
    ZCL_ATTR_BASIC_CLICK_3_LEVEL,
    ZCL_CLUSTER_BASIC,
    ZCL_CLUSTER_LEVEL_CONTROL,
    ZCL_CLUSTER_MULTISTATE_INPUT_BASIC,
    ZCL_CLUSTER_ON_OFF,
    ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG,
    ZCL_CMD_LEVEL_MOVE,
    ZCL_CMD_LEVEL_MOVE_TO_LEVEL_WITH_ON_OFF,
    ZCL_CMD_LEVEL_STOP,
    ZCL_CMD_ONOFF_OFF,
    ZCL_CMD_ONOFF_ON,
    ZCL_CMD_ONOFF_TOGGLE,
    ZCL_LEVEL_MOVE_DOWN,
    ZCL_LEVEL_MOVE_UP,
    ZCL_ONOFF_CONFIGURATION_BINDED_MODE_LONG,
    ZCL_ONOFF_CONFIGURATION_BINDED_MODE_RISE,
    ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT,
    ZCL_ONOFF_CONFIGURATION_RELAY_MODE_DETACHED,
    ZCL_ONOFF_CONFIGURATION_RELAY_MODE_LONG,
    ZCL_ONOFF_CONFIGURATION_RELAY_MODE_RISE,
    ZCL_ONOFF_CONFIGURATION_RELAY_MODE_SHORT,
    ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_OFFON,
    ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_ONOFF,
    ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE,
    ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SMART_OPPOSITE,
    ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SMART_SYNC,
    ZCL_ONOFF_CONFIGURATION_SWITCH_TYPE_MOMENTARY,
    ZCL_ONOFF_CONFIGURATION_SWITCH_TYPE_MOMENTARY_NC,
)


@pytest.fixture()
def momentary_device(device: Device, relay_button_pair: RelayButtonPair) -> Device:
    device.zcl_switch_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_SWITCH_TYPE_MOMENTARY
    )
    return device


def test_toggle_mode_rise_mode_relay_control(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_RISE
    )

    momentary_device.press_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1

    momentary_device.release_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1

    momentary_device.press_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.release_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0


def test_toggle_mode_short_press_mode_relay_control(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_SHORT
    )
    momentary_device.press_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.release_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1

    momentary_device.press_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1

    momentary_device.release_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.press_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.step_time(2_000)  # Long press
    momentary_device.release_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0


def test_toggle_mode_long_press_mode_relay_control(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_LONG
    )
    momentary_device.click_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.press_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.step_time(2_000)  # Long press

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1

    momentary_device.release_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1


def test_toggle_mode_detached_mode_relay_control(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_DETACHED
    )
    momentary_device.click_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.long_click_button(relay_button_pair.button_pin)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0


# OnOff Commands Tests for Momentary Mode


@pytest.mark.parametrize(
    "actions,expected_cmd",
    [
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE, ZCL_CMD_ONOFF_TOGGLE),
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_ONOFF, ZCL_CMD_ONOFF_ON),
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_OFFON, ZCL_CMD_ONOFF_OFF),
    ],
    ids=["toggle", "on_off", "off_on"],
)
def test_momentary_mode_onoff_commands_rise_mode(
    momentary_device: Device,
    relay_button_pair: RelayButtonPair,
    actions: int,
    expected_cmd: int,
):
    momentary_device.zcl_switch_binding_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_RISE
    )
    momentary_device.zcl_switch_actions_set(
        relay_button_pair.switch_endpoint,
        actions,
    )

    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint, ZCL_CLUSTER_ON_OFF, expected_cmd
    )

    momentary_device.clear_events()
    momentary_device.release_button(relay_button_pair.button_pin)
    momentary_device.step_time(100)  # Wait a bit to ensure no command is sent
    assert len(momentary_device.zcl_list_cmds()) == 0


@pytest.mark.parametrize(
    "actions,expected_cmd",
    [
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE, ZCL_CMD_ONOFF_TOGGLE),
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_ONOFF, ZCL_CMD_ONOFF_ON),
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_OFFON, ZCL_CMD_ONOFF_OFF),
    ],
    ids=["toggle", "on_off", "off_on"],
)
def test_momentary_mode_onoff_commands_short_mode(
    momentary_device: Device,
    relay_button_pair: RelayButtonPair,
    actions: int,
    expected_cmd: int,
):
    momentary_device.zcl_switch_binding_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT
    )
    momentary_device.zcl_switch_actions_set(
        relay_button_pair.switch_endpoint,
        actions,
    )

    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(100)
    assert len(momentary_device.zcl_list_cmds()) == 0

    momentary_device.release_button(relay_button_pair.button_pin)
    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint, ZCL_CLUSTER_ON_OFF, expected_cmd
    )


@pytest.mark.parametrize(
    "actions,expected_cmd",
    [
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE, ZCL_CMD_ONOFF_TOGGLE),
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_ONOFF, ZCL_CMD_ONOFF_ON),
        (ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_OFFON, ZCL_CMD_ONOFF_OFF),
    ],
    ids=["toggle", "on_off", "off_on"],
)
def test_momentary_mode_onoff_commands_long_mode(
    momentary_device: Device,
    relay_button_pair: RelayButtonPair,
    actions: int,
    expected_cmd: int,
):
    momentary_device.zcl_switch_binding_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_LONG
    )
    momentary_device.zcl_switch_actions_set(
        relay_button_pair.switch_endpoint,
        actions,
    )

    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(100)
    assert len(momentary_device.zcl_list_cmds()) == 0

    momentary_device.release_button(relay_button_pair.button_pin)

    momentary_device.step_time(100)
    assert len(momentary_device.zcl_list_cmds()) == 0

    momentary_device.long_click_button(relay_button_pair.button_pin)

    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint, ZCL_CLUSTER_ON_OFF, expected_cmd
    )


def test_momentary_mode_onoff_commands_smart_sync(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_binding_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_RISE
    )
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_RISE
    )
    momentary_device.zcl_switch_actions_set(
        relay_button_pair.switch_endpoint,
        ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SMART_SYNC,
    )

    momentary_device.zcl_relay_on(relay_button_pair.relay_endpoint)

    momentary_device.press_button(relay_button_pair.button_pin)
    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint, ZCL_CLUSTER_ON_OFF, ZCL_CMD_ONOFF_OFF
    )

    momentary_device.clear_events()
    momentary_device.release_button(relay_button_pair.button_pin)
    momentary_device.step_time(100)
    assert len(momentary_device.zcl_list_cmds()) == 0


def test_momentary_mode_onoff_commands_smart_opposite(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_binding_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_RISE
    )
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_RISE
    )
    momentary_device.zcl_switch_actions_set(
        relay_button_pair.switch_endpoint,
        ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SMART_OPPOSITE,
    )

    momentary_device.zcl_relay_on(relay_button_pair.relay_endpoint)

    momentary_device.press_button(relay_button_pair.button_pin)
    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint, ZCL_CLUSTER_ON_OFF, ZCL_CMD_ONOFF_ON
    )

    momentary_device.clear_events()
    momentary_device.release_button(relay_button_pair.button_pin)
    momentary_device.step_time(100)
    assert len(momentary_device.zcl_list_cmds()) == 0


# Level Control Commands Tests for Momentary Mode


def test_momentary_mode_level_control_commands_long_press(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(2_000)

    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_MOVE,
    )

    momentary_device.release_button(relay_button_pair.button_pin)

    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_STOP,
    )


@pytest.mark.parametrize(
    "move_rate",
    [1, 20, 255],
)
def test_momentary_mode_level_control_commands_use_configured_step(
    momentary_device: Device, relay_button_pair: RelayButtonPair, move_rate: int
):
    momentary_device.write_zigbee_attr(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG,
        ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_LEVEL_MOVE_RATE,
        move_rate,
    )
    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(2_000)

    cmd_data = momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_MOVE,
    )
    assert cmd_data.data[1] == move_rate

    momentary_device.release_button(relay_button_pair.button_pin)

    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_STOP,
    )


def test_momentary_mode_level_control_direction_alternates(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    # First long press - should start with one direction
    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(2_000)
    cmd_data = momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_MOVE,
    )
    assert cmd_data.data[0] == ZCL_LEVEL_MOVE_UP
    momentary_device.release_button(relay_button_pair.button_pin)
    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_STOP,
    )
    momentary_device.clear_events()

    # Second long press - direction should alternate
    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(2_000)
    cmd_data = momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_MOVE,
    )
    assert cmd_data.data[0] == ZCL_LEVEL_MOVE_DOWN
    momentary_device.release_button(relay_button_pair.button_pin)
    momentary_device.wait_for_cmd_send(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_LEVEL_CONTROL,
        ZCL_CMD_LEVEL_STOP,
    )


def test_momentary_mode_no_level_control_in_short_press(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.step_time(500)  # Short duration
    momentary_device.release_button(relay_button_pair.button_pin)

    momentary_device.step_time(100)

    assert not any(
        cmd
        for cmd in momentary_device.zcl_list_cmds()
        if cmd.cluster == ZCL_CLUSTER_LEVEL_CONTROL
    )


@pytest.mark.parametrize(
    "long_press_duration_ms",
    [500, 1000, 2000, 3000],  # Test different long press durations
)
def test_momentary_mode_long_press_duration_configuration(
    momentary_device: Device,
    relay_button_pair: RelayButtonPair,
    long_press_duration_ms: int,
):
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_LONG
    )
    momentary_device.write_zigbee_attr(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG,
        ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_LONG_PRESS_DUR,
        long_press_duration_ms,
    )

    momentary_device.press_button(relay_button_pair.button_pin)

    momentary_device.step_time(long_press_duration_ms - 100)
    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 0

    momentary_device.step_time(100)

    assert momentary_device.zcl_relay_get(relay_button_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(relay_button_pair.relay_pin) == 1


@pytest.mark.parametrize(
    "relay_index",
    [1, 2, 3],
)
def test_momentary_mode_relay_index_configuration(
    momentary_device: Device,
    relay_index: int,
    relay_button_pairs: list[RelayButtonPair],
):
    momentary_device.write_zigbee_attr(
        relay_button_pairs[0].switch_endpoint,
        ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG,
        ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_RELAY_INDEX,
        relay_index,
    )

    momentary_device.click_button(relay_button_pairs[0].button_pin)

    target_pair = relay_button_pairs[relay_index - 1]

    assert momentary_device.zcl_relay_get(target_pair.relay_endpoint) == "1"
    assert momentary_device.get_gpio(target_pair.relay_pin) == 1

    momentary_device.click_button(relay_button_pairs[0].button_pin)

    assert momentary_device.zcl_relay_get(target_pair.relay_endpoint) == "0"
    assert momentary_device.get_gpio(target_pair.relay_pin) == 0


@pytest.mark.parametrize(
    "invalid_relay_index",
    [0, 100, 255],
)
def test_momentary_mode_relay_index_invalid_values(
    momentary_device: Device,
    relay_button_pair: RelayButtonPair,
    invalid_relay_index: int,
):
    momentary_device.write_zigbee_attr(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG,
        ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_RELAY_INDEX,
        invalid_relay_index,
    )

    momentary_device.click_button(relay_button_pair.button_pin)

    momentary_device.step_time(100)


# Test multistate state


def test_momentary_mode_multistate_value(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "0"
    )

    momentary_device.press_button(relay_button_pair.button_pin)

    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "1"
    )
    momentary_device.step_time(2_000)  # Long press
    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "2"
    )

    momentary_device.release_button(relay_button_pair.button_pin)

    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "0"
    )


def test_momentary_mode_multistate_value_normaly_closed(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_mode_set(
        relay_button_pair.switch_endpoint,
        ZCL_ONOFF_CONFIGURATION_SWITCH_TYPE_MOMENTARY_NC,
    )

    # Do one cycle to allow button to get to correct state
    momentary_device.press_button(relay_button_pair.button_pin)
    momentary_device.release_button(relay_button_pair.button_pin)

    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "1"
    )

    momentary_device.step_time(2_000)  # Long press
    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "2"
    )

    momentary_device.press_button(relay_button_pair.button_pin)

    assert (
        momentary_device.zcl_switch_get_multistate_value(
            relay_button_pair.switch_endpoint
        )
        == "0"
    )


def test_momentary_mode_multistate_action_reporting(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.press_button(relay_button_pair.button_pin)
    assert (
        momentary_device.zcl_switch_await_multistate_value_reported_change(
            relay_button_pair.switch_endpoint
        )
        == "1"
    )

    momentary_device.step_time(2_000)
    assert (
        momentary_device.zcl_switch_await_multistate_value_reported_change(
            relay_button_pair.switch_endpoint
        )
        == "2"
    )

    momentary_device.release_button(relay_button_pair.button_pin)
    assert (
        momentary_device.zcl_switch_await_multistate_value_reported_change(
            relay_button_pair.switch_endpoint
        )
        == "0"
    )


def test_long_press_duration_zero_doesnt_freeze_device(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.zcl_switch_relay_mode_set(
        relay_button_pair.switch_endpoint, ZCL_ONOFF_CONFIGURATION_RELAY_MODE_LONG
    )
    momentary_device.write_zigbee_attr(
        relay_button_pair.switch_endpoint,
        ZCL_CLUSTER_ON_OFF_SWITCH_CONFIG,
        ZCL_ATTR_ONOFF_CONFIGURATION_SWITCH_LONG_PRESS_DUR,
        0,
    )

    momentary_device.press_button(relay_button_pair.button_pin)

    # Just to check device is responsive
    momentary_device.get_gpio(relay_button_pair.relay_pin, refresh=True)


# --- click counting: double click = explicit Off, click_N events ---

MULTISTATE_CLICK_1 = 5
MULTISTATE_CLICK_2 = 6
MULTISTATE_CLICK_3 = 7


def _cmds(device: Device) -> list[int]:
    time.sleep(0.3)  # the stub reports its events asynchronously
    return [c.cmd for c in device.zcl_list_cmds()]


@pytest.mark.parametrize(
    "binding_mode",
    [
        ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT,
        ZCL_ONOFF_CONFIGURATION_BINDED_MODE_RISE,
    ],
    ids=["short", "rise"],
)
def test_momentary_double_click_sends_off_instead_of_toggle(
    momentary_device: Device, relay_button_pair: RelayButtonPair, binding_mode: int
):
    ep = relay_button_pair.switch_endpoint
    momentary_device.zcl_switch_binding_mode_set(ep, binding_mode)
    momentary_device.zcl_switch_actions_set(
        ep, ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE
    )
    momentary_device.clear_events()

    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(50)
    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(600)

    cmds = [c for c in _cmds(momentary_device) if c in (ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF)]
    assert cmds == [ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF]


def test_momentary_two_slow_clicks_are_two_toggles(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    ep = relay_button_pair.switch_endpoint
    momentary_device.zcl_switch_binding_mode_set(
        ep, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT
    )
    momentary_device.zcl_switch_actions_set(
        ep, ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE
    )
    momentary_device.clear_events()

    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(600)
    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(600)

    cmds = [c for c in _cmds(momentary_device) if c in (ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF)]
    assert cmds == [ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_TOGGLE]


def test_momentary_double_click_keeps_explicit_on_action(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    ep = relay_button_pair.switch_endpoint
    momentary_device.zcl_switch_binding_mode_set(
        ep, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT
    )
    momentary_device.zcl_switch_actions_set(
        ep, ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_ONOFF
    )
    momentary_device.clear_events()

    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(50)
    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(600)

    cmds = [c for c in _cmds(momentary_device) if c in (ZCL_CMD_ONOFF_ON, ZCL_CMD_ONOFF_OFF)]
    assert cmds == [ZCL_CMD_ONOFF_ON, ZCL_CMD_ONOFF_ON]


def _multistate_changes(device: Device, ep: int) -> int:
    time.sleep(0.3)  # the stub reports its events asynchronously
    return sum(
        1
        for e in device._events
        if e.kind == "zcl_attr_change"
        and int(e.payload["ep"]) == ep
        and int(e.payload["cluster"], 16) == ZCL_CLUSTER_MULTISTATE_INPUT_BASIC
    )


def test_momentary_click_event_is_reported_after_window(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    ep = relay_button_pair.switch_endpoint
    momentary_device.clear_events()
    for _ in range(3):
        momentary_device.click_button(relay_button_pair.button_pin)
        momentary_device.step_time(50)
    before = _multistate_changes(momentary_device, ep)
    # window (250 ms) is over: click event reported, then back to "not pressed"
    momentary_device.step_time(300)
    assert _multistate_changes(momentary_device, ep) == before + 1  # click value
    momentary_device.step_time(400)
    assert _multistate_changes(momentary_device, ep) == before + 2  # fall-back
    assert momentary_device.zcl_switch_get_multistate_value(ep) == "0"


def test_momentary_long_press_is_not_a_click(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    ep = relay_button_pair.switch_endpoint
    momentary_device.clear_events()
    momentary_device.long_click_button(relay_button_pair.button_pin)
    before = _multistate_changes(momentary_device, ep)
    momentary_device.step_time(600)
    assert _multistate_changes(momentary_device, ep) == before


def _click3_cmds(device: Device, ep: int, pin: str) -> list[tuple[int, bytes]]:
    device.zcl_switch_binding_mode_set(ep, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT)
    device.zcl_switch_actions_set(
        ep, ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE
    )
    device.clear_events()
    for _ in range(3):
        device.click_button(pin)
        device.step_time(50)
    device.step_time(600)
    time.sleep(0.3)  # the stub reports its events asynchronously
    return [
        (c.cmd, c.data)
        for c in device.zcl_list_cmds()
        if c.cmd
        in (
            ZCL_CMD_ONOFF_TOGGLE,
            ZCL_CMD_ONOFF_OFF,
            ZCL_CMD_LEVEL_MOVE_TO_LEVEL_WITH_ON_OFF,
        )
    ]


def test_momentary_triple_click_moves_to_decent_level(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    cmds = _click3_cmds(
        momentary_device,
        relay_button_pair.switch_endpoint,
        relay_button_pair.button_pin,
    )
    # only the toggle at press time; the bright command after the window
    assert [c for c, _ in cmds] == [
        ZCL_CMD_ONOFF_TOGGLE,
        ZCL_CMD_LEVEL_MOVE_TO_LEVEL_WITH_ON_OFF,
    ]
    assert cmds[1][1][0] == 254  # default level


def test_momentary_triple_click_level_zero_means_off(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    momentary_device.write_zigbee_attr(1, ZCL_CLUSTER_BASIC, ZCL_ATTR_BASIC_CLICK_3_LEVEL, "0")
    cmds = _click3_cmds(
        momentary_device,
        relay_button_pair.switch_endpoint,
        relay_button_pair.button_pin,
    )
    assert [c for c, _ in cmds] == [ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF]


def test_momentary_multi_click_sends_nothing_before_the_count_is_known(
    momentary_device: Device, relay_button_pair: RelayButtonPair
):
    ep = relay_button_pair.switch_endpoint
    momentary_device.zcl_switch_binding_mode_set(
        ep, ZCL_ONOFF_CONFIGURATION_BINDED_MODE_SHORT
    )
    momentary_device.zcl_switch_actions_set(
        ep, ZCL_ONOFF_CONFIGURATION_SWITCH_ACTION_TOGGLE_SIMPLE
    )
    momentary_device.clear_events()
    momentary_device.click_button(relay_button_pair.button_pin)
    momentary_device.step_time(50)
    momentary_device.click_button(relay_button_pair.button_pin)
    # inside the window: only the toggle of press 1 has been sent
    cmds = [c for c in _cmds(momentary_device) if c in (ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF)]
    assert cmds == [ZCL_CMD_ONOFF_TOGGLE]
    momentary_device.step_time(600)
    cmds = [c for c in _cmds(momentary_device) if c in (ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF)]
    assert cmds == [ZCL_CMD_ONOFF_TOGGLE, ZCL_CMD_ONOFF_OFF]
