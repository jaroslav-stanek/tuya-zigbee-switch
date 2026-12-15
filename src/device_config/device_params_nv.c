#include "device_params_nv.h"
#include "hal/nvm.h"
#include "nvm_items.h"

uint8_t  g_multi_press_reset_count = 10;
uint16_t g_click_window_ms         = 250; // 0 = click counting off
uint8_t  g_click_3_level           = 254; // 3rd press of a click sequence, 0 = Off

void device_params_load_from_nv(void) {
    uint8_t          value;
    hal_nvm_status_t st =
        hal_nvm_read(NV_ITEM_MULTI_PRESS_RESET_COUNT, sizeof(value),
                     (uint8_t *)&value);

    if (st == HAL_NVM_SUCCESS) {
        g_multi_press_reset_count = value;
    }

    uint16_t click_window;
    st = hal_nvm_read(NV_ITEM_CLICK_WINDOW, sizeof(click_window),
                      (uint8_t *)&click_window);
    if (st == HAL_NVM_SUCCESS) {
        g_click_window_ms = click_window;
    }

    uint8_t click_3_level;
    st = hal_nvm_read(NV_ITEM_CLICK_3_LEVEL, sizeof(click_3_level),
                      (uint8_t *)&click_3_level);
    if (st == HAL_NVM_SUCCESS) {
        g_click_3_level = click_3_level;
    }
}

void device_params_set_multi_press_reset_count(uint8_t value) {
    g_multi_press_reset_count = value;
    hal_nvm_write(NV_ITEM_MULTI_PRESS_RESET_COUNT, sizeof(value),
                  (uint8_t *)&value);
}

void device_params_set_click_window_ms(uint16_t value) {
    g_click_window_ms = value;
    hal_nvm_write(NV_ITEM_CLICK_WINDOW, sizeof(value), (uint8_t *)&value);
}

void device_params_set_click_3_level(uint8_t value) {
    g_click_3_level = value;
    hal_nvm_write(NV_ITEM_CLICK_3_LEVEL, sizeof(value), (uint8_t *)&value);
}
