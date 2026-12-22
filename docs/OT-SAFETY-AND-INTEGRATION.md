# Operational Technology (OT), Robotics and Integration Safety

## Purpose

Provide a safe architecture for connecting agricultural machinery, drones, irrigation systems, pumps, sensors, greenhouses and industrial equipment to the digital platform.

## Supported integration patterns

- REST APIs and authenticated webhooks for business systems.
- MQTT over TLS for IoT telemetry and controlled device messaging.
- OPC UA through a secured industrial gateway.
- Modbus RTU/TCP only through a protected site gateway and an explicit device register map.
- Vendor SDK/API adapters where documented and authorised.
- Store-and-forward edge buffering for intermittent rural connectivity.

Compatibility is assessed per system. The platform cannot connect to an arbitrary system without a supported interface, documentation, network path, credentials and owner authorisation.

## Safety boundary

**The cloud platform must not be the sole safety controller for physical equipment.**

- Local PLC/controller and physical emergency-stop functions remain authoritative.
- Safety interlocks, geofencing, operating envelopes and safe-state behaviour are enforced locally.
- Loss of internet or cloud service must not create unsafe motion or chemical application.
- Remote commands are disabled by default and require device registration, operator role, approval policy, command expiry and full audit.
- High-risk actions require local confirmation and applicable site procedures.
- Drone flight and chemical application follow aviation rules, product labels, agronomist approval and trained-operator requirements.
- Irrigation automation must consider water source limits, pump protection, pressure/flow bounds and manual override.
- Test all command paths in simulation or a controlled test bench before field deployment.

## Initial phased rollout

1. Inventory equipment, vendors, controller models, protocols and owners.
2. Establish segmented network and edge gateway identity.
3. Connect read-only telemetry first; validate units, timestamps, device identity and sensor quality.
4. Add alarms and maintenance workflows.
5. Conduct hazard analysis and site-specific risk assessment.
6. Only then enable tightly scoped commands with local interlocks and supervised commissioning.

## Device record minimum

Each device should have a unique ID, site/farm association, owner, manufacturer/model, firmware, protocol, gateway, calibration state, safety classification, maintenance status, authorised operators and connectivity health.

## Command audit minimum

Record requesting user/service, role, device, command, parameters, approval, issue time, expiry, gateway acknowledgement, final device state, failure reason and correlation ID. Do not log secrets.

## Cybersecurity

Use unique device credentials, certificate rotation, encrypted transport, signed commands where supported, network segmentation, allow-listed endpoints, least privilege, firmware lifecycle management, vulnerability handling and offline recovery procedures.
