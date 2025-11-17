"""Sensor Plattform für Guido Test."""
from __future__ import annotations

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import translation
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, LOGGER

SENSOR_DESCRIPTIONS: tuple[SensorEntityDescription, ...] = (
    SensorEntityDescription(
        key="test_sensor",
        translation_key="test_sensor",
        has_entity_name=True,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Setze die Sensor Plattform auf."""
    async_add_entities(
        GuidoTestSensor(entry, description) for description in SENSOR_DESCRIPTIONS
    )


class GuidoTestSensor(SensorEntity):
    """Representation eines Guido Test Sensors."""

    def __init__(
        self,
        entry: ConfigEntry,
        description: SensorEntityDescription,
    ) -> None:
        """Initialisiere den Sensor."""
        self._entry = entry
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_v3_{description.key}"
        self._attr_translation_key = description.translation_key
        self._attr_native_value = 42.0
        self._attr_native_unit_of_measurement = "°C"
        self._attr_has_entity_name = True
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            translation_key="guido_test_device",
            manufacturer="Guido",
            model="Test Device",
        )

    async def async_update(self) -> None:
        """Aktualisiere den Sensor-Wert (Dummy-Update)."""
        # Simuliere einen sich ändernden Wert
        if self._attr_native_value is not None:
            self._attr_native_value = (self._attr_native_value + 0.1) % 100

    async def async_added_to_hass(self) -> None:
        """Nach dem Hinzufügen zusätzliche Informationen loggen."""
        await super().async_added_to_hass()
        await self._async_log_translation_state()

    async def _async_log_translation_state(self) -> None:
        language = self.hass.config.language or "unknown"
        translation_key = self.entity_description.translation_key
        LOGGER.info(
            "Entity %s nutzt translation_key '%s'",
            self.entity_id,
            translation_key,
        )
        LOGGER.info("Aktuelle HA-Sprache laut Entity: %s", language)

        if not translation_key:
            LOGGER.error("Entity %s hat keinen translation_key.", self.entity_id)
            return

        try:
            translations = await translation.async_get(self.hass, language, DOMAIN)
        except Exception as err:
            LOGGER.error("Übersetzungen konnten nicht geladen werden: %s", err)
            return

        platform_domain = getattr(self.platform, "domain", "unknown")
        entry = (
            translations.get("entity", {})
            .get(platform_domain, {})
            .get(DOMAIN, {})
            .get(translation_key)
        )
        if entry:
            LOGGER.info(
                "Gefundene Übersetzung für %s/%s (%s): %s",
                platform_domain,
                translation_key,
                language,
                entry,
            )
        else:
            LOGGER.error(
                "Keine Übersetzung für %s/%s in Sprache %s gefunden.",
                platform_domain,
                translation_key,
                language,
            )

