# Moes SR-ZS (TS0726, `_TZ3002_vaq2bfcu`): 5-button build

**Status: viable, experimental.** Tested over the air on one switch (Zigbee2MQTT). Not tested on a second device, not soaked for long.
Base: upstream `c02f5ff5`. Board: `SWITCH_MOES_SCENE_TS0726_5BTN`, Zigbee model `MS33-5` (the stock 4-button build reports `MS33`).

## What it does
- 5 buttons + 3 relays = 8 endpoints (the Telink SDK limit): switch endpoints 1-5, relay endpoints 6-8.
- No room for the dummy 4th relay of the 4-button build, so buttons 4 and 5 start **detached**: they report presses and bind to bulbs, they do not toggle anything on the switch.
- Detached relay mode: the indicator LED flashes 3 times (200 ms on, 150 ms off) instead of one 50 ms blink. Other modes are unchanged.
- Config: `vaq2bfcu;MS33-5;SB6u;RB5;ID3i;SC1u;RB4;ID7i;SC4u;RD2;IC0i;SB7u;IA0i;SB1u;IA1i;M;`. The pins of button 5 (`B1`, LED `A1`) come from upstream's `alt_config_str`.
- Zigbee2MQTT names: `switch_0..4`, `relay_left`, `relay_middle`, `relay_right`.

## Other changes
- `switch_clusters` array 4 -> 5 with an overflow guard (`config_parser.c`).
- NVM migration v2 (`NVM_MIGRATIONS_VERSION` = 2): on upgrade from v1 the stored device config is deleted once, because a stored config always wins over the built-in one and would keep the old layout.
- `ZCL_REPORTING_TABLE_NUM` 12 -> 16: the old layout fills 12 slots; without this Reconfigure fails with `INSUFFICIENT_SPACE` on endpoint 5.
- The stub takes the migrations version from the `NVM_MIGRATIONS_VERSION` file; tests `test_moes_five_button.py` and `test_nvm_migration_v2.py`.
- Workflow `Build Moes 5-button` (builds only this board, unmodified SDK).

## Install (Zigbee2MQTT)
1. Run the workflow (or push to the branch), download the artifact `moes-firmware`.
2. Put `.zigbee` files in `<data>/ota-moes/` and `index_5BTN_forced.json` in `<data>/`.
3. Save your current firmware first (the 4-button file and its index) so you can go back.
4. Settings -> OTA -> "OTA index override file name" = `index_5BTN_forced.json`, restart Zigbee2MQTT, update **only** the one switch (about 20 minutes).
5. Interview, then replace `external_converters/switch_custom.js` with the one from the artifact, restart, Reconfigure.
   Tip: remove the `romasku.deviceConfig(...)` line from the `MS33-5` definition. The 80-character config string cannot be read in a single Zigbee frame (about 74 characters is the limit, see issue #332); every read times out after 30 s and blocks the device's command queue.

## Known limits
- No wired recovery assumed: a bad image on a switch you cannot flash by wire is not repairable.
- The 10-press reset did not remove a stored config in testing.
- Position of button 5 to be confirmed; 6 buttons need the SDK limit raised from 8 to 10 (untested).
- Long-press dimming down goes to "off" (upstream behaviour).
