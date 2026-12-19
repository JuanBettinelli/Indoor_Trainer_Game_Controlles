"""Resolve runtime device addresses from the local devices.json file."""

from __future__ import annotations

from device_config import DEFAULT_CONFIG_PATH, configured_address, configured_addresses, load_device_config


LEGACY_INDOOR_TRAINER_ADDRESS = ""
LEGACY_CADENCE_SENSOR_ADDRESS = ""


def address_for(role: str, legacy_address: str = "") -> str:
    """Return a configured address, or an empty string before device setup."""
    address = configured_address(load_device_config(), role)
    if address:
        return address
    return ""


def addresses_for(role: str) -> list[str] | None:
    """Return saved addresses; None means no devices.json exists yet."""
    if not DEFAULT_CONFIG_PATH.exists():
        return None
    return configured_addresses(load_device_config(), role)


INDOOR_TRAINER_ADDRESS = address_for("indoor_trainer", LEGACY_INDOOR_TRAINER_ADDRESS)
POWER_METER_ADDRESS = address_for("power_meter")
CADENCE_SENSOR_ADDRESS = address_for("cadence_sensor", LEGACY_CADENCE_SENSOR_ADDRESS)
SPEED_SENSOR_ADDRESS = address_for("speed_sensor")
HEART_RATE_SENSOR_ADDRESS = address_for("heart_rate_sensor")

