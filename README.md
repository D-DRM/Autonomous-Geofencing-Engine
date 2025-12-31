# Autonomous Geofencing Engine 

### Overview
This is a standalone geospatial monitoring tool designed to track vehicle positions against a restricted "Forbidden Zone". It uses spherical trigonometry to determine if a vehicle is within a safe radius or has breached a security boundary.

### Core Logic
* **Haversine Formula:** Implemented the Great Circle distance calculation to account for the Earth's curvature, providing much higher accuracy than standard Euclidean distance for GPS coordinates.
* **Batch Processing:** Designed to handle multiple vehicle coordinates simultaneously and return real-time status alerts.

### The Challenges
* **The "Flat Earth" Trap:** My first version used simple $a^2 + b^2 = c^2$ math. I quickly realized this would fail for long-distance tracking in a real telematics system, so I researched and implemented the **Haversine Formula**.
* **The "Radians" Bug:** I spent an hour debugging why my distance was 4,000 miles off. I discovered that Python's `math` functions require **Radians**, but my input was in **Decimal Degrees**. Adding the `math.radians()` conversion fixed it.