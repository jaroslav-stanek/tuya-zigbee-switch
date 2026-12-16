#ifndef DEVICE_CONFIG_NVM_ITEMS_H_
#define DEVICE_CONFIG_NVM_ITEMS_H_

#define MAX_RELAYS                       5
#define MAX_SWITCHES                     5
#define MAX_COVER_SWITCHES               3
#define MAX_COVERS                       3

#define NV_ITEM_CURRENT_VERSION_IN_NV    1
#define NV_ITEM_DEVICE_CONFIG            2
#define NV_ITEM_BASIC_CLUSTER_DATA       3
// switch_idx and relay_idx below are zero indexes, e.g. first switch has
// switch_idx = 0
// Switches 0..4 keep their old slots. A sixth switch gets a separate slot, so
// that stored relay/cover settings do not move.
#define MAX_SWITCH_CLUSTERS              6
#define NV_ITEM_EXTRA_SWITCH_BASE        40
#define NV_ITEM_SWITCH_CLUSTER_DATA(switch_idx)                  \
        ((switch_idx) < MAX_SWITCHES                             \
           ? (NV_ITEM_BASIC_CLUSTER_DATA + 1 + (switch_idx))     \
           : (NV_ITEM_EXTRA_SWITCH_BASE + (switch_idx) - MAX_SWITCHES))
#define NV_ITEM_RELAY_CLUSTER_DATA(relay_idx) \
        (NV_ITEM_BASIC_CLUSTER_DATA + MAX_SWITCHES + 1 + relay_idx)
#define NV_ITEM_COVER_SWITCH_CONFIG(cover_switch_idx) \
        (NV_ITEM_BASIC_CLUSTER_DATA + MAX_SWITCHES + MAX_RELAYS + 1 + cover_switch_idx)
#define NV_ITEM_COVER_CONFIG(cover_idx)                                                    \
        (NV_ITEM_BASIC_CLUSTER_DATA + MAX_SWITCHES + MAX_RELAYS + MAX_COVER_SWITCHES + 1 + \
         cover_idx)

// 3 + 5 (switches) + 5 (relays) + 3 (cover switches) + 3 (covers) = 19
// Adding room for future items, so starting from 32
#define NV_ITEM_DEVICE_TYPE                32

#define NV_ITEM_MULTI_PRESS_RESET_COUNT    33
#define NV_ITEM_POLL_CONTROL_CONFIG        34
#define NV_ITEM_CLICK_WINDOW               35
#define NV_ITEM_CLICK_3_LEVEL              36
// per relay, separate item so the old relay config item keeps its size: max on time in seconds
#define NV_ITEM_RELAY_MAX_ON(relay_idx)    (50 + (relay_idx))
// per switch (separate item, the old switch config keeps its size): Zigbee scene id sent instead of On (0 = plain On)
#define NV_ITEM_SWITCH_SCENE_ID(switch_idx) (60 + (switch_idx))
// per switch: bit mask of the own relays that are ON in the scene (0xff = all on, the default)
#define NV_ITEM_SWITCH_SCENE_RELAYS(switch_idx) (70 + (switch_idx))

#endif /* DEVICE_CONFIG_NVM_ITEMS_H_ */
