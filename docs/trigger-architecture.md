# Trigger Architecture

## Web trigger (optional)
Start:
    sudo systemctl start haunt-web.service
Open:
    http://hauntpi.local:5000  → START SHOW
Stop:
    sudo systemctl stop haunt-web.service

## Future inputs (phase 2)
- Step pad / button → Pi GPIO input with pull-down
- PIR motion sensor (long 2-wire) → GPIO input
- Fog/lighting → second relay or smart outlet
