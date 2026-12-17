#ifndef _RELAY_CLUSTER_H_
#define _RELAY_CLUSTER_H_

#include "base_components/led.h"
#include "base_components/relay.h"
#include <stdint.h>

#include "hal/tasks.h"
#include "hal/zigbee.h"

typedef struct {
    uint8_t              relay_idx;
    uint8_t              endpoint;
    uint8_t              startup_mode;
    uint8_t              indicator_led_mode;
    hal_zigbee_attribute attr_infos[5];
    // Scenes server (standard Zigbee scenes: a group scene_store/scene_recall reaches this relay, also from another device)
    hal_zigbee_attribute scene_attr_infos[5];
    uint8_t              scene_count;
    uint8_t              scene_current;
    uint16_t             scene_group;
    uint8_t              scene_valid;
    uint8_t              scene_name_support;
    relay_t *            relay;
    led_t *              indicator_led;
    uint8_t              indicator_state;
    // Maximum on time (0xff03, seconds, 0 = unlimited): counted from every off->on change, switches the relay off
    // whatever the source of the on (button, group command, HA) - a safety ceiling that works with HA and the coordinator down.
    uint16_t             max_on_seconds;
    uint8_t              was_on;
    hal_task_t           max_task;   // ceiling, armed only on an off->on change, never extended
    hal_task_t           timed_task; // OnWithTimedOff (0x42), restarted by every such command
} zigbee_relay_cluster;

void relay_cluster_add_to_endpoint(zigbee_relay_cluster *cluster,
                                   hal_zigbee_endpoint *endpoint);

void relay_cluster_on(zigbee_relay_cluster *cluster);
void relay_cluster_off(zigbee_relay_cluster *cluster);
void relay_cluster_toggle(zigbee_relay_cluster *cluster);

void relay_cluster_report(zigbee_relay_cluster *cluster);

void update_relay_clusters();

void relay_cluster_callback_attr_write_trampoline(uint8_t endpoint,
                                                  uint16_t attribute_id);

#endif
