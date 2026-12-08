# Changelog

All notable changes to the Balancing Services REST API will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.21.0] - 2026-12-08

### Added
- Experimental `isForStandardProduct` on balancing capacity bid, price, procured volume and demand groups (`/balancing/capacity/bids`, `/balancing/capacity/prices`, `/balancing/capacity/procured-volumes`, `/balancing/capacity/demand`), backported from v2: whether the capacity is procured for a European standard balancing energy product (MARI for mFRR, PICASSO for aFRR). The Python client's models carry it as `is_for_standard_product`

### Changed
- Balancing capacity bid, price, procured volume and demand groups are now split by `isForStandardProduct`, as in v2: it is set for Slovakia, Czechia, France and Poland (always false for FCR), null elsewhere. In those areas, a procurement's standard and specific product capacity, which prices, procured volumes and demand served as one group and bids as two groups with nothing to tell them apart, now come as two groups identical in every other field, procurement included (e.g. Slovakia's mFRR). Elsewhere capacity bids are no longer split by product: an area's bids from before and after a change of product now share one group. A client keying capacity groups on their other fields alone must add `isForStandardProduct` (treat absent as null) to its key, and drop the groups it stored for those areas under the old key. A client on an earlier Python client version finds the field in a group's `additional_properties`; from 1.21.0 it is the typed `is_for_standard_product` attribute (`UNSET` when absent, equivalent to `None`) and no longer in `additional_properties`

## [1.20.0] - 2026-07-22

### Added
- Support for the `UA` area (Ukraine IPS); the corresponding EIC code `10Y1001C--000182` is added to the `EicCode` enum; `UAH` is added to the `Currency` enum since UA prices are denominated in hryvnia

## [1.19.0] - 2026-07-12

### Added
- Support for the `BALTICS` area, the Baltic LFC block that Estonia (`EE`), Latvia (`LV`) and Lithuania (`LT`) balance as one market; the corresponding EIC code `10Y1001A1001A94A` is added to the `EicCode` enum

## [1.18.0] - 2026-07-09

### Added
- Experimental endpoint for balancing capacity demand (`/balancing/capacity/demand`): the balancing capacity the TSO set out to procure, grouped per procurement so it can be compared against procured volumes. Each demand splits into the total requirement (`totalDemandInMw`) and the in-area floor (`localDemandInMw`), and each procurement group carries a `demandBasis` (`additive`/`substitutive`) telling whether it adds to the delivery period's total requirement or restates demand of an earlier procurement

### Fixed
- Corrected the cross-border available capacity endpoint (`/balancing/cross-border/available-capacity`) description: the value is no longer described as net of scheduled flows
- Updated the cross-border available capacity endpoint's parameter examples to a border and reserve type the API actually serves (`mFRR` on `ES`–`PT` instead of `aFRR` on `FI`–`SE3`)

## [1.17.0] - 2026-07-07

### Added
- Experimental endpoint for current (provisional) total imbalance volumes (`/imbalance/total-volumes/current`): the open area control error at 1-minute resolution, published near real time and superseded by the settled volumes on `/imbalance/total-volumes`

## [1.16.0] - 2026-06-16

### Added
- Experimental endpoint for cross-border available capacity (`/balancing/cross-border/available-capacity`)

## [1.15.0] - 2026-06-10

### Added
- Experimental endpoints for balancing energy demand (`/balancing/energy/demand`) and satisfied balancing energy demand (`/balancing/energy/satisfied-demand`)

### Changed
- The offered balancing energy volumes endpoint (`/balancing/energy/offered-volumes`) is no longer experimental and is now considered stable

## [1.14.0] - 2026-06-03

### Added
- Explicit-unit field names across response schemas, so the unit is unambiguous from the field name alone: `volumeInMw` (alongside `volume` in `BalancingEnergyVolume`, `BalancingCapacityVolume`, and energy bids), `averagePowerInMw` (alongside `averagePowerMW` in total imbalance volumes), `capacityInMw` (alongside `capacity` in capacity bids), `pricePerMwh` (alongside `price` in imbalance, balancing energy, day-ahead, cross-border marginal prices, and energy bids), and `pricePerMwPerHour` (alongside `price` in capacity prices and capacity bids). Each new field carries the same value as the field it replaces

### Deprecated
- The ambiguous unit-less fields `volume`, `averagePowerMW`, `capacity`, and `price` are deprecated in favour of their explicit-unit counterparts (`volumeInMw`, `averagePowerInMw`, `capacityInMw`, `pricePerMwh`, `pricePerMwPerHour`). They remain populated in v1 and will be removed in the next major version

## [1.13.0] - 2026-05-29

### Added
- Support for the aggregate `IT` (Italy) area, returning data aggregated across the Italian bidding zones (`IT_NORTH`, `IT_CENTER_NORTH`, `IT_CENTER_SOUTH`, `IT_SOUTH`, `IT_CALABRIA`, `IT_SICILY`, `IT_SARDINIA`); the corresponding EIC code `10YIT-GRTN-----B` is added to the `EicCode` enum

## [1.12.0] - 2026-05-21

### Added
- Cursor-based pagination for the cross-border balancing energy volumes endpoint (`/balancing/energy/cross-border-volumes`) via optional `cursor` and `limit` query parameters

### Deprecated
- The non-paginated mode of the cross-border balancing energy volumes endpoint (`/balancing/energy/cross-border-volumes`) — omitting both `cursor` and `limit` to receive the full result set in one response — is deprecated. In the next major version `limit` will take a default value when omitted, so requests will always be paginated rather than returning the full result set in a single response

## [1.11.0] - 2026-05-13

### Added
- Experimental endpoint for day-ahead energy prices (`/energy/day-ahead/prices`)

## [1.10.0] - 2026-04-30

### Changed
- Cross-border balancing energy volumes endpoint (`/balancing/energy/cross-border-volumes`) now splits results by activation type — for mFRR, `direct` and `scheduled` activations are returned as separate entries; non-mFRR reserve types use `not_applicable`

## [1.9.0] - 2026-04-28

### Added
- Experimental endpoint for cross-border balancing energy volumes (`/balancing/energy/cross-border-volumes`)

## [1.8.0] - 2026-03-23

### Added
- Experimental endpoint for cross-border purchased marginal prices (`/balancing/energy/cross-border-marginal-prices`)

## [1.7.1] - 2026-03-16

### Added
- CLI: handle rate limiting (HTTP 429) with automatic retries using the Retry-After header
- Document `Retry-After` and `X-RateLimit-Limit` response headers on 429 responses in OpenAPI spec

## [1.7.0] - 2026-03-02

### Added
- Support for CHF (Swiss Franc) currency
- Document price units (currency/MWh, currency/MW per hour) in endpoint descriptions

## [1.6.0] - 2026-01-30

### Added
- Experimental endpoint for offered balancing energy volumes (`/balancing/energy/offered-volumes`)
- Experimental endpoint for cross-zonal capacity allocation (`/balancing/capacity/cross-zonal-allocation`)

## [1.5.1] - 2025-11-09

### Fixed
- Python client crash when `procuredAt` field is `null` in `BalancingCapacityPrices` and `BalancingCapacityVolumes` responses (#8)

## [1.5.0] - 2025-11-07

### Added
- Support for Germany (DE) as a unified area in addition to existing German TSO areas

## [1.4.1] - 2025-10-25

### Changed
- Reorder `procuredAt` field to appear before `prices` and `volumes` arrays in `BalancingCapacityPrices` and `BalancingCapacityVolumes` schemas

## [1.4.0] - 2025-10-25

### Added
- Support for Python 3.13 in the Python client library

## [1.3.0] - 2025-10-25

### Changed
- Move `procuredAt` field from individual price/volume items to `BalancingCapacityPrices` and `BalancingCapacityVolumes` containers

## [1.2.0] - 2025-10-25

### Added
- Support for `symmetric` direction in balancing services to enable FCR (Frequency Containment Reserve) products
- Support for additional currencies: HUF (Hungarian Forint), PLN (Polish Zloty), and RON (Romanian Leu)
- Version bumping script (`scripts/bump-version.sh`) to automate version updates across repository files
- Automated Python client publishing workflow

## [1.1.1] - 2025-10-24

### Fixed
- Python client documentation examples now use correct types (`Area` enum and `datetime` objects) instead of strings (#1318)

### Added
- Automated tests for README code examples to prevent documentation drift

## [1.1.0] - 2025-10-22

### Added
- Official Python client library generated from OpenAPI specification
- `procuredAt` timestamp field to `BalancingCapacityPrice` and `BalancingCapacityVolume` schemas (#1)
  - Enables distinguishing between multiple procurement rounds (e.g., D-2 vs D-1 auctions)
  - Marked as EXPERIMENTAL - may change without standard deprecation period
  - Optional field, initially rolled out for markets with multiple auctions

### Changed
- Simplified Python client README by removing endpoint listing to avoid documentation drift

## [1.0.0] - 2025-10-20

### Added
- Initial public release of Balancing Services REST API specification
- Imbalance prices endpoint (`/imbalance/prices`)
- Imbalance total volumes endpoint (`/imbalance/total-volumes`)
- Balancing energy activated volumes endpoint (`/balancing/energy/activated-volumes`)
- Balancing energy prices endpoint (`/balancing/energy/prices`)
- Balancing energy bids endpoint (`/balancing/energy/bids`)
- Balancing capacity bids endpoint (`/balancing/capacity/bids`)
- Balancing capacity prices endpoint (`/balancing/capacity/prices`)
- Balancing capacity procured volumes endpoint (`/balancing/capacity/procured-volumes`)
- Support for 40+ European areas (AT, BE, BG, CH, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IT, LT, LV, NL, NO, PL, PT, RO, RS, SE, SI, SK)
- Cursor-based pagination for large result sets (bids endpoints)
- Bearer token authentication
- RFC 7807 Problem Details error handling
- Support for multiple reserve types (FCR, aFRR, mFRR, RR)
- UTC timestamp-based period filtering
- OpenAPI 3.0.3 specification

[Unreleased]: https://github.com/balancing-services/rest-api/compare/v1.21.0...HEAD
[1.21.0]: https://github.com/balancing-services/rest-api/compare/v1.20.0...v1.21.0
[1.20.0]: https://github.com/balancing-services/rest-api/compare/v1.19.0...v1.20.0
[1.19.0]: https://github.com/balancing-services/rest-api/compare/v1.18.0...v1.19.0
[1.18.0]: https://github.com/balancing-services/rest-api/compare/v1.17.0...v1.18.0
[1.17.0]: https://github.com/balancing-services/rest-api/compare/v1.16.0...v1.17.0
[1.16.0]: https://github.com/balancing-services/rest-api/compare/v1.15.0...v1.16.0
[1.15.0]: https://github.com/balancing-services/rest-api/compare/v1.14.0...v1.15.0
[1.14.0]: https://github.com/balancing-services/rest-api/compare/v1.13.0...v1.14.0
[1.13.0]: https://github.com/balancing-services/rest-api/compare/v1.12.0...v1.13.0
[1.12.0]: https://github.com/balancing-services/rest-api/compare/v1.11.0...v1.12.0
[1.11.0]: https://github.com/balancing-services/rest-api/compare/v1.10.0...v1.11.0
[1.10.0]: https://github.com/balancing-services/rest-api/compare/v1.9.0...v1.10.0
[1.9.0]: https://github.com/balancing-services/rest-api/compare/v1.8.0...v1.9.0
[1.7.1]: https://github.com/balancing-services/rest-api/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/balancing-services/rest-api/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/balancing-services/rest-api/compare/v1.5.1...v1.6.0
[1.5.1]: https://github.com/balancing-services/rest-api/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/balancing-services/rest-api/compare/v1.4.1...v1.5.0
[1.4.1]: https://github.com/balancing-services/rest-api/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/balancing-services/rest-api/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/balancing-services/rest-api/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/balancing-services/rest-api/compare/v1.1.1...v1.2.0
[1.1.1]: https://github.com/balancing-services/rest-api/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/balancing-services/rest-api/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/balancing-services/rest-api/releases/tag/v1.0.0
