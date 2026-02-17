# Real-Time Delivery Exception Tracking System

### 🚀 Project Overview
In logistics, identifying the "exceptions" (failures) is more critical than monitoring successful deliveries. This project is a **"Software Detective"** tool designed to scan shipment logs and automatically flag operational bottlenecks that require immediate intervention.

### 🛠️ Tech Stack
* **Python (Pandas & NumPy):** Used for automated data processing and exception categorization logic.
* **Microsoft Excel:** Used for advanced data visualization, PivotTable analytics, and real-time dashboarding.
* **CSV Data Handling:** Simulation of real-world logistics data logs.

### 🧠 Logic & Exception Categorization
The system uses a Python-based monitoring script to scan every shipment and assign a status based on specific business rules:
* **Critical:** Automatically flags any shipment with a "Canceled" status.
* **Stale Update:** Flags shipments that haven't had a status update in more than 5 days.
* **Late:** Identifies shipments that have surpassed their Expected Delivery Date.
* **Healthy:** Shipments moving within the standard SLA (Service Level Agreement).

### 📊 Dashboard Preview
![Dashboard Preview](dashboard.png)
*(Note: This dashboard provides a visual health report of the entire delivery network at a glance.)*

### 📁 Project Structure
* `exception_generator.py`: The Python engine that processes raw logs and applies exception logic.
* `Final_Exception_Dashboard.xlsx`: The final interactive dashboard with PivotTables and Charts