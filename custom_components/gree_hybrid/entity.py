"""Publish shared Gree entity metadata to Home Assistant.

The coordinator owns the discovered device state. This module maps that
state to the device registry and exposes transport diagnostics to entities.
"""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo as HADeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import DeviceDataUpdateCoordinator


class GreeCloudEntity(CoordinatorEntity[DeviceDataUpdateCoordinator]):
    """Register the coordinator’s device identity for each entity it serves."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: DeviceDataUpdateCoordinator) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        device = coordinator.device
        info = device.device_info
        model = info.model.strip() if isinstance(info.model, str) else None

        # Some device metadata can contain the firmware image name. Pass None
        # explicitly so Home Assistant clears an incorrectly stored model.
        if model and model.lower().endswith(".bin"):
            model = None

        self._attr_device_info = HADeviceInfo(
            identifiers={(DOMAIN, info.mac)},
            name=info.name,
            manufacturer="Gree",
            model=model or None,
            sw_version=device.version,
        )

    @property
    def extra_state_attributes(self) -> dict[str, str]:
        """Expose the selected route for diagnostics."""
        return {"transport": self.coordinator.transport}
