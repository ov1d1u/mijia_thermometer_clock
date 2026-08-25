"""Constants for the Mijia Temperature and Humidity Monitor Clock integration."""

DOMAIN = "mijia_thermometer_clock"
CONF_TIME = "time"

SERVICE_SET_TIME = "set_time"
SERVICE_SYNC_TIME = "sync_time"

DEVICE_CONNECTED = "event.connected"
DEVICE_DISCONNECTED = "event.disconnected"
CONFIG_UPDATED = "event.config_updated"

CONNECTION_TIMEOUT = 120
RETRY_INTERVAL = 10
DISCONNECT_DELAY = 30
