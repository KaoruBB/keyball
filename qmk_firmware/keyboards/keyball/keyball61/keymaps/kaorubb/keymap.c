// SPDX-License-Identifier: GPL-2.0-or-later
#include QMK_KEYBOARD_H

// Store only the 44 physical keys instead of the sparse 10x8 matrix.
#define KAORUBB_LAYOUT(...) { __VA_ARGS__ }
#define KAORUBB_KEYMAP_STORAGE kaorubb_keymaps[][44]
#define KAORUBB_DYNAMIC_MOUSE
#include "../../../keyball44/keymaps/kaorubb/keymap.c"

// One-based indices into the shared layout's argument order. Zero means KC_NO.
static const uint8_t PROGMEM kaorubb_key_positions[MATRIX_ROWS][MATRIX_COLS] = {
    { 0, 0, 0, 0, 0, 0, 0, 0},
    { 1, 2, 3, 0, 4, 5, 6, 0},
    {13,14,15, 0,16,17,18, 0},
    {25,26,27, 0,28,29,30, 0},
    { 0, 0,37, 0,38,39,40,41},
    { 0, 0, 0, 0, 0, 0, 0, 0},
    {12,11,10, 0, 9, 8, 7, 0},
    {24,23,22, 0,21,20,19, 0},
    {36,35,34, 0,33,32,31, 0},
    { 0,44, 0, 0, 0, 0,43,42},
};

// QMK 0.29.0 introspection needs this type to determine the layer count.
// The lookup below replaces its raw accessor, so LTO removes this unused array.
// https://github.com/qmk/qmk_firmware/blob/0.29.0/quantum/keymap_introspection.c
const uint16_t PROGMEM keymaps[MOUSE + 1][MATRIX_ROWS][MATRIX_COLS] = {0};

// Only M, comma and dot differ from transparent on the common mouse layer.
static const uint16_t PROGMEM kaorubb_mouse_keys[] = {KC_BTN1, KC_BTN2, SCRL_MO};

uint16_t keymap_key_to_keycode(uint8_t layer, keypos_t key) {
    if (layer > MOUSE || key.row >= MATRIX_ROWS || key.col >= MATRIX_COLS) return KC_TRNS;
    uint8_t pos = pgm_read_byte(&kaorubb_key_positions[key.row][key.col]);
    if (!pos) return KC_NO;
    if (layer == MOUSE) return pos >= 32 && pos <= 34 ? pgm_read_word(&kaorubb_mouse_keys[pos - 32]) : KC_TRNS;
    return pgm_read_word(&kaorubb_keymaps[layer][pos - 1]);
}
