# Smart Kart – IoT-Based Electronic Shopping Cart with Built-in Billing

An IoT-based smart shopping cart system built with Raspberry Pi and RFID technology. Customers scan products with RFID tags, view real-time billing, and complete secure payments—all from a single kiosk interface.

---

## Overview

Smart Kart modernizes the retail checkout experience by eliminating traditional barcode scanning. Products are tagged with RFID chips and automatically detected when placed in or removed from the cart. The system generates invoices, processes payments via Razorpay, and sends confirmations through SMS and email.

**Year:** 2021

---

## Features

| Feature | Description |
|---------|-------------|
| **RFID Product Scanning** | Instant product detection using MFRC522 RFID reader |
| **Real-time Billing** | Live cart updates with running total |
| **Cart Management** | Add/remove items, update quantities dynamically |
| **OTP Verification** | SMS-based customer authentication via Twilio |
| **Payment Gateway** | Secure transactions through Razorpay |
| **Invoice Generation** | Automated PDF invoices with QR codes |
| **Email Notifications** | Invoice delivery to customer email |
| **Inventory Management** | MySQL database with product tracking (local or AWS RDS) |

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Hardware | Raspberry Pi 3B+, MFRC522 RFID Reader |
| Backend | Python 3 |
| GUI | Tkinter |
| Database | MySQL / AWS RDS |
| Payments | Razorpay API |
| SMS | Twilio API |
| Email | SMTP (Gmail) |
| Invoice | InvoiceGenerator |

---

## System Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   RFID Reader   │────▶│   Raspberry Pi   │────▶│  MySQL Database │
│   (MFRC522)     │     │   (Python App)   │     │  (Local / AWS)  │
└─────────────────┘     └────────┬─────────┘     └─────────────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
              ┌──────────┐ ┌──────────┐ ┌──────────┐
              │ Razorpay │ │  Twilio  │ │  Email   │
              │ Payment  │ │   SMS    │ │ Invoice  │
              └──────────┘ └──────────┘ └──────────┘
```

---

## Project Structure

```
SmartKart/
├── smartkart.py                    # Main GUI application
├── invoiceNew.py                   # PDF invoice generation
├── sendMsg.py                      # Twilio SMS/OTP service
├── sendEmail.py                    # Email invoice delivery
├── app.py                          # Razorpay Flask server
├── app.html                        # Payment gateway page (original)
├── app2.html                       # Payment page template (customized)
├── productslist.csv                # Product database (importable)
├── Major_Project_Documentation.pdf # Full project documentation
├── images/                         # Product images & assets
│   ├── logo.png
│   └── thanks.jpg
└── README.md
```

---

## Installation

### Prerequisites

**Hardware (for full RFID flow)**
- Raspberry Pi (3B+ or later recommended)
- MFRC522 RFID Reader Module + RFID tags/cards
- Internet access (for cloud DB, Razorpay, Twilio)

**Software**
- Python 3.7+
- MySQL Server (local or AWS RDS)

### Hardware Setup

1. Connect MFRC522 to Raspberry Pi GPIO pins:

   | MFRC522 Pin | Raspberry Pi GPIO |
   |-------------|-------------------|
   | SDA | GPIO 8 (CE0) |
   | SCK | GPIO 11 (SCLK) |
   | MOSI | GPIO 10 (MOSI) |
   | MISO | GPIO 9 (MISO) |
   | RST | GPIO 25 |
   | GND | Ground |
   | 3.3V | 3.3V Power |

2. Enable SPI on Raspberry Pi:
   ```bash
   sudo raspi-config
   # Navigate to Interface Options → SPI → Enable
   ```

### Software Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smart-kart.git
   cd smart-kart
   ```

2. **Install dependencies**
   ```bash
   # Core dependencies
   pip install pillow mysql-connector-python numpy flask
   pip install InvoiceGenerator razorpay twilio tksheet
   
   # Raspberry Pi specific (only if using RFID hardware)
   pip install mfrc522 RPi.GPIO
   ```
  ## Python Dependencies

  Based on the project documentation, the following packages are used:
  - Tkinter
  - Pillow (PIL)
  - mysql-connector-python
  - numpy
  - Flask
  - InvoiceGenerator
  - razorpay
  - twilio
  - re (standard library)
  
  Install example (adjust as needed):
  - `pip install pillow mysql-connector-python numpy flask InvoiceGenerator razorpay twilio`
  
  If you run this on Raspberry Pi with RFID:
  - `pip install mfrc522 RPi.GPIO`
  
  ## Configuration
  
  This project requires credentials for:
  - MySQL database
  - Razorpay API keys
  - Twilio (SMS) credentials
  - Email (SMTP) credentials
  
  Recommended approach:
  1. Do not hardcode secrets in source files.
  2. Store credentials in environment variables or a `.env` file (and add it to `.gitignore`).

3. **Configure environment variables**

   Create a `.env` file (add to `.gitignore`):
   ```bash
   # Database
   SMARTKART_DB_HOST=localhost
   SMARTKART_DB_USER=user
   SMARTKART_DB_PASSWORD=your_password
   SMARTKART_DB_NAME=mydatabase
   
   # Razorpay
   RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxxx
   RAZORPAY_KEY_SECRET=your_secret
   
   # Twilio
   TWILIO_ACCOUNT_SID=your_account_sid
   TWILIO_AUTH_TOKEN=your_auth_token
   TWILIO_PHONE=+1xxxxxxxxxx
   
   # Email
   SMTP_EMAIL=your_email@gmail.com
   SMTP_PASSWORD=your_app_password
   ```

4. **Configure MySQL database**
   ```sql
   CREATE DATABASE mydatabase;
   USE mydatabase;
   
   CREATE TABLE productslist (
       sno INT PRIMARY KEY,
       name_of_the_product VARCHAR(100),
       Category VARCHAR(50),
       Type VARCHAR(50),
       Brand VARCHAR(50),
       Total_Available_Quantity INT,
       Cost_per_Quantity DECIMAL(10,2),
       Product_id VARCHAR(20),
       Image VARCHAR(255)
   );
   ```

5. **Import product data from CSV**
   ```bash
   # Using MySQL command line or import productslist.csv via MySQL Workbench
   ```

---

## Usage

### 1. Start the Application
```bash
python smartkart.py
```

### 2. Shopping Workflow

| Step | Action |
|------|--------|
| 1 | Click **Start Shopping** on welcome screen |
| 2 | Scan products using RFID or enter Product ID manually |
| 3 | View items and running total in cart |
| 4 | Add/remove items as needed |
| 5 | Click **Check Out** when ready |

### 3. Checkout Process

| Step | Action |
|------|--------|
| 1 | Enter customer details (name, email, phone) |
| 2 | Click **Send OTP** and verify via SMS |
| 3 | Complete payment through Razorpay gateway |
| 4 | Receive PDF invoice via email |

### 4. Payment Server (if running separately)
```bash
python app.py
# Opens at http://127.0.0.1:5000/
```

---

## Database Schema

| Field | Type | Description |
|-------|------|-------------|
| `sno` | INT | Serial number (Primary Key) |
| `name_of_the_product` | VARCHAR | Product name |
| `Category` | VARCHAR | Category (Dairy, Snacks, etc.) |
| `Type` | VARCHAR | Product variant |
| `Brand` | VARCHAR | Manufacturer brand |
| `Total_Available_Quantity` | INT | Stock count |
| `Cost_per_Quantity` | DECIMAL | Unit price (₹) |
| `Product_id` | VARCHAR | Unique RFID tag identifier |
| `Image` | VARCHAR | Product image path |

---

## Local Testing (Without Hardware)

If running without Raspberry Pi or RFID reader:

1. Comment out RFID-related imports in `smartkart.py`:
   ```python
   # import RPi.GPIO as GPIO
   # from mfrc522 import SimpleMFRC522
   ```

2. Use manual Product ID entry instead of RFID scanning

3. Test with known product IDs from `productslist.csv`:
   - `MIDATOAM001` — Milk (Amul Toned)
   - `CHSNCHLA001` — Chips (Lays Chilli)
   - `DACHSICA001` — Dairy Milk (Silk)

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| **GUI opens but cart is empty** | Verify MySQL credentials and database connection |
| **RFID scan not working** | Check MFRC522 wiring; ensure SPI is enabled |
| **Payment page fails** | Verify Razorpay API keys; confirm Flask server is running |
| **Email not sending** | Check SMTP credentials; use Gmail App Password |
| **SMS not sending** | Verify Twilio credentials; check trial account limitations |
| **Product not found** | Confirm Product ID in database matches scanned/entered ID |

---

## Documentation

See `Major_Project_Documentation.pdf` for:
- Detailed system architecture
- Algorithm and workflow diagrams
- Hardware setup with pinout diagrams
- Payment flow implementation
- Screenshots and results

---

## Future Enhancements

- Weight sensor integration for theft prevention
- Mobile app for customer self-checkout
- Real-time inventory alerts
- Analytics dashboard for store management
- Multi-language support
- Barcode fallback for non-RFID products

---

## Contributors

**Team Smart Kart** (2021)

---

## License

This project was developed for educational purposes.

---

## Acknowledgments

- [Razorpay](https://razorpay.com/) — Payment gateway
- [Twilio](https://www.twilio.com/) — SMS services
- [InvoiceGenerator](https://pypi.org/project/InvoiceGenerator/) — PDF generation
