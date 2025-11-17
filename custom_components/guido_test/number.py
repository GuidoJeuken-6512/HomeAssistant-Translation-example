"""Number Sensor Plattform für Guido Test."""
from __future__ import annotations

from homeassistant.components.number import NumberEntity, NumberEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, LOGGER

NUMBER_DESCRIPTIONS: tuple[NumberEntityDescription, ...] = (
    NumberEntityDescription(
        key="test_number",
        translation_key="test_number",
        has_entity_name=True,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Setze die Number Plattform auf."""
    async_add_entities(
        GuidoTestNumber(entry, description) for description in NUMBER_DESCRIPTIONS
    )


class GuidoTestNumber(NumberEntity):
    """Representation eines Guido Test Number Sensors."""

    def __init__(
        self,
        entry: ConfigEntry,
        description: NumberEntityDescription,
    ) -> None:
        """Initialisiere den Number Sensor."""
        self._entry = entry
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_v3_{description.key}"
        self._attr_translation_key = description.translation_key
        self._attr_native_value = 0.0
        self._attr_native_min_value = 0.0
        self._attr_native_max_value = 100.0
        self._attr_native_step = 1.0
        self._attr_has_entity_name = True
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            translation_key="guido_test_device",
            manufacturer="Guido",
            model="Test Device",
        )

    async def async_set_native_value(self, value: float) -> None:
        """Setze den Wert."""
        self._attr_native_value = value
        self.async_write_ha_state()

    async def async_added_to_hass(self) -> None:
        """Nach dem Hinzufügen zusätzliche Informationen loggen."""
        await super().async_added_to_hass()
        language = self.hass.config.language or "unknown"
        translation_key = self.entity_description.translation_key
        if not translation_key:
            self._attr_has_entity_name = False
            LOGGER.info(
                "Entity %s hat keinen translation_key, fallback auf statischen Namen.",
                self.entity_id,
            )
            return
        LOGGER.info(
            "Entity %s nutzt translation_key '%s'",
            self.entity_id,
            translation_key,
        )
        LOGGER.info("Aktuelle HA-Sprache laut Entity: %s", language)

