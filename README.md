<div align="center">
  <img src="docs/assets/motum_logo.webp" alt="Motum logo" width="112" />

  <h1>Motum DB</h1>

  <p>
    <strong>Open, JSON-based relational database of source-verified automotive specifications, engines, and platforms.</strong>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Schema-v2-7F52FF?style=flat-square" alt="Schema v2" />
    <img src="https://img.shields.io/badge/Format-JSON-333333?style=flat-square&logo=json&logoColor=white" alt="JSON" />
    <img src="https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-4285F4?style=flat-square&logo=creativecommons&logoColor=white" alt="CC BY-NC-SA 4.0" />
  </p>

  <p>
    <strong>English</strong> · <a href="README.pt-BR.md">Português (BR)</a>
  </p>
</div>

---

## Overview

**Motum DB** is a structured, source-verified automotive dataset designed to power the [Motum](https://github.com/EuFellipeLima/motum-app-android) Android app and any other client that needs reliable mechanical data instead of inconsistent scraped spec sheets.

Records are organized in a relational JSON structure that connects **platforms**, **engine families**, **engine variants**, **vehicle generations**, and **specific trims** — avoiding data duplication while preserving full mechanical genealogy.

---

## Repository Structure

| Path | Purpose |
| :--- | :--- |
| **`platforms/`** | Chassis and architectural foundations (e.g., `vw_mqb`, `vw_ab9`, `honda_cca`, `gm_4200`). |
| **`engines/`** | Engine families and specific tune/code variants (e.g., `vw_ea211` → `cwla`, `honda_r` → `r20z1`). |
| **`electric_motors/`** | Reserved for electric traction motor specifications *(upcoming)*. |
| **`vehicles/`** | Core catalog organized by `brand/model/` with generation files and a `trims/` subfolder linking engines and platforms. |
| **`templates/`** | Commented `.jsonc` templates defining Schema v2 for platforms, engines, electric motors, generations, and combustion/hybrid/electric trims. |
| **`version.json`** | Release manifest read by clients (`schema_version`, `version_code`, `download_url`, and `update_summary`) to sync packaged `motum_db.zip` archives from GitHub Releases. |
| **`*.json` (root)** | Index files (`vehicles.json`, `engines.json`, `platforms.json`, `electric_motors.json`). |

---

## Design Principles

* **Translation Keys (i18n):** Technical attributes are stored as standardized keys (e.g., `"susp_indep_macpherson"`) rather than hardcoded prose, allowing clients to localize every spec sheet cleanly.
* **SI Measurement Standards:** All numeric values follow the International System of Units or absolute base units (e.g., **kg**, **kW**, **Nm**, **mm**, **L**, **bar**). Client apps handle dynamic conversion to regional formats (HP, CV, kgfm, lb-ft, psi, inches, mpg).
* **Source Verification:** Every record includes a `"sources"` block referencing primary documentation (manufacturer brochures, owner's manuals, or technical bulletins).
* **Schema Compatibility:** `version.json` declares `schema_version` (currently **v2**) so clients can guard against breaking structural changes before downloading an update.

---

## Related Repositories

| Repository | Purpose | License |
| :--- | :--- | :--- |
| **[motum-app-android](https://github.com/EuFellipeLima/motum-app-android)** | Native Android client | Source-available |
| **motum-db** *(this repo)* | Source-verified vehicle, engine, and platform datasets | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| **[motum-media](https://github.com/EuFellipeLima/motum-media)** | Vehicle photo pipeline and curated image manifests | Scripts: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) · Photos: individual licenses per file |

---

## Contributing

Contributions are welcome — whether adding a new trim, mapping an engine family, or correcting an existing specification:

1. Use the corresponding schema in [`templates/`](templates/) (`.jsonc`) as your starting point (strip comments before saving as `.json`).
2. Follow the existing `snake_case` naming and SI unit conventions.
3. Cite your primary source in the `"sources"` object.
4. Open a Pull Request describing the addition or fix.

---

## License

Motum DB is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**.

You are free to use, share, and adapt this database for personal or non-commercial projects, provided you give appropriate credit and distribute derivatives under the same license. See [`LICENSE`](LICENSE) for details.

*Disclaimer: Vehicle names, model designations, and trademarks belong to their respective owners and are used purely for informational and technical reference purposes.*
