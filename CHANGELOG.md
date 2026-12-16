# Changelog

## 0.2.4 - 2026-12-16

- Show the discovered device model and report firmware separately in Home Assistant.


## 0.2.3 - 2026-12-16

- Show the standard 16–30 °C (61–86 °F) thermostat range in Home Assistant.


## 0.2.2 - 2026-10-09

- Start responsive units even when another unit is offline. Reload the integration
  after the skipped unit returns online to discover it again.
- Keep automatic setup retries when no units respond and clean up failed transports.

## 0.2.1 - 2026-09-11

- Add a self-contained Gree protocol layer with local UDP control and Gree+ cloud fallback.
- Expose each air conditioner as a native Home Assistant climate entity.
- Add HACS metadata, project branding, installation guidance, and account-safety instructions.
- Render the project icon correctly inside HACS.
