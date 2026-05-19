"""Constants for the SAVNO integration."""

DOMAIN = "savno"

SAVNO_HOST = "https://appadmin.savnoservizi.it"

# SAVNO values are daily, so polling every 8 hourse is more than enough
DEFAULT_SCAN_INTERVAL = 28800
MIN_SCAN_INTERVAL = 360
