# Motum DB 🚗

An open, JSON-based relational database for vehicle specifications, engines, and platforms. 

Motum DB is designed to be highly scalable, using a "cascade" file structure that connects automotive platforms, engine codes, and specific vehicle trims into a single, standardized, and translatable format.

## 📂 Project Structure

The database is divided into four main pillars to avoid data duplication and keep the information accurate:

* **`/platforms`**: The chassis and architectural foundations (e.g., VW AB9, PQ24).
* **`/engines`**: Engine families and their specific tune variants, categorized by strict engine codes (e.g., VW EA111, GM Família I).
* **`/vehicles`**: The core of the database. Organized by `Brand > Model > Generation`. It uses a base organizer file to link specific trims to their respective engines and platforms.
* **`/assets`**: Logos and visual assets organized by brand.

## 🚀 Inaugural Commit
To demonstrate the database architecture, our very first registered vehicle is the Brazilian classic **2006 Volkswagen Gol G4 Plus 1.0**. Check out `/vehicles/Volkswagen/Gol/G4/` to see how the trims and engines are connected!

## 🌍 Translation System
Motum DB does not hardcode technical specifications in pure English or Portuguese. Instead, it uses **Translation Keys** (e.g., `"susp_indep_macpherson"`). This allows any front-end application to parse the JSON and translate the components into the user's native language using their own string resources.

## 📏 Measurement Standards
To maintain consistency, all data in this repository strictly follows the International System of Units (SI) or absolute standard values:
* **Weight:** Kilograms (kg)
* **Power:** Kilowatts (kW)
* **Torque:** Newton-meters (Nm)
* **Dimensions:** Millimeters (mm)
* **Capacity:** Liters (L)

*Note: Client applications should handle the conversions to local formats (like HP, CV, kgfm, or inches).*

## 🤝 Contributing
Contributions are highly encouraged! Whether you are adding a new trim, mapping an entire engine family, or just fixing a typo, feel free to open a Pull Request. Please ensure that:
1. You follow the existing JSON structure.
2. You provide the source link for your data in the `"sources"` object at the bottom of the JSON file.

## ⚖️ License
Motum DB is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. 

You are free to use, share, and adapt this database for personal or open-source projects, provided you give appropriate credit and do not use it for commercial purposes. See the `LICENSE` file for more details.

*Disclaimer: Brand logos, vehicle names, and trademarks are the property of their respective owners and are used purely for informational purposes.*