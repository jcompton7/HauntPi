# Wiring

## Pi → Relay (inputs)
| Pi GPIO | Pi Pin | Relay IN | Channel |
|--------:|:------:|:--------:|:-------:|
| 18      | 12     | IN1      | CH1     |
| 23      | 16     | IN2      | CH2     |
| 24      | 18     | IN3      | CH3     |
| 25      | 22     | IN4      | CH4     |
| 5V      | 2      | DC+      | —       |
| GND     | 6      | DC−      | —       |

> Board is low-trigger; we run with ACTIVE_HIGH=True so LEDs are OFF idle and flash ON when firing.

## Relay → Props (outputs)
Each prop uses its channel’s screw block:
[ NC ] [ COM ] [ NO ]

Wire 2-conductor: COM = red, NO = black (convention only).

Rules
- Use COM + NO only (ignore NC).
- One prop per channel; no shared screws; no copper whiskers.

## Smoke tests
    sudo systemctl stop haunt-web.service   # if using the web trigger
    python3 scripts/relay_click_each.py     # verify one channel at a time
    python3 scripts/run_show_once.py        # fire sequence with 10s gaps
