#ifndef _SWITCH_CLUSTER_H_
#define _SWITCH_CLUSTER_H_

#include "base_components/button.h"
#include "base_components/led.h"
#include "hal/tasks.h"
#include "hal/zigbee.h"
#include <stdint.h>

typedef struct {
    uint8_t  mode;
    uint8_t  action;
    uint8_t  relay_mode;
    uint8_t  relay_index;
    uint16_t button_long_press_duration;
    uint8_t  level_move_rate;
    uint8_t  binded_mode;
} zigbee_switch_cluster_config;

typedef struct {
    uint8_t              switch_idx;
    uint8_t              endpoint;
    uint8_t              mode;
    uint8_t              action;
    uint8_t              relay_mode;
    uint8_t              relay_index;
    uint8_t              binded_mode;
    button_t *           button;
    hal_zigbee_attribute attr_infos[11];
    uint16_t             multistate_state;
    hal_zigbee_attribute multistate_attr_infos[4];
    uint8_t              level_move_rate;
    uint8_t              scene_relays; // 0xff08: own relays that are ON when the scene is recalled (bit r = relay r, 0xff = all), own NV item
    uint8_t              scene_id; // 0xff07: Zigbee scene recalled instead of On (0 = plain On), own NV item
    uint8_t              level_move_direction;
    led_t *              indicator_led;
    uint8_t              indicator_state; // 0xff06, not stored in NV
    // Click counting: presses that follow each other within the click window
    // form one sequence; its count is reported (through the multistate value)
    // when the window ends.
    uint8_t              click_cnt;
    uint8_t              click_pending;   // a sequence is waiting for its report
    uint8_t              click_fallback;  // click value sent, "not pressed" follows
    hal_task_t           click_task;
} zigbee_switch_cluster;

void switch_cluster_add_to_endpoint(zigbee_switch_cluster *cluster,
                                    hal_zigbee_endpoint *endpoint);

void switch_cluster_callback_attr_write_trampoline(uint8_t endpoint,
                                                   uint16_t attribute_id);

void update_switch_clusters(void);

#endif
