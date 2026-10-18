#pragma once

#undef LAYER_STATE_8BIT
#define LAYER_STATE_16BIT

// The left identification grid reads low on QMK 0.29.0, as on Keyball44.
#define SPLIT_HAND_MATRIX_GRID_LOW_IS_LEFT
#define TAP_CODE_DELAY 5
#define POINTING_DEVICE_AUTO_MOUSE_ENABLE
#define AUTO_MOUSE_DEFAULT_LAYER 12

// QMK 0.29.0 WS2812 uses the new name directly, before rgblight.h is included.
#undef RGBLED_NUM
#define RGBLIGHT_LED_COUNT 74

// No layer uses OSM/OSL; keep Mod-Tap, Layer-Tap and Tap-Toggle enabled.
// https://docs.qmk.fm/squeezing_avr#config-h-settings
#define NO_ACTION_ONESHOT
