# Adminer Database Management

## 🗄️ **Database Management Interface**

Adminer is a lightweight, single-file database management tool that provides a web interface for MySQL.

## 🚀 **Access Adminer**

**URL**: http://localhost:8080/adminer.php

## 🔐 **Database Connection Details**

When you visit Adminer, use these credentials:

- **System**: MySQL
- **Server**: `localhost`
- **Username**: `doctor_user`
- **Password**: `password123`
- **Database**: `doctor_assistant`

## 📋 **What You Can Do**

- ✅ **View Tables**: Browse all database tables
- ✅ **Execute Queries**: Run SQL queries
- ✅ **View Data**: Browse and edit table data
- ✅ **Export Data**: Export tables to CSV/SQL
- ✅ **Import Data**: Import data from files
- ✅ **Structure**: View table schemas

## 🛠️ **Starting Adminer**

If the server stops, restart it:

```bash
cd /Users/ajitg/playground/Doctor-Assistant/adminer
php -S localhost:8080
```

## 📊 **Available Tables**

- `doctors` - Doctor profiles and schedules
- `patients` - Patient information
- `appointments` - Appointment bookings
- `doctor_availability` - Doctor availability slots

## 🏥 **Available Specialties**

- **General Physician** (2 doctors) - Dr. Priya Sharma, Dr. Rajesh Patel
- **Cardiology** - Dr. Sarah Johnson
- **Dermatology** - Dr. Michael Chen
- **Orthopedics** - Dr. Emily Rodriguez
- **Neurology** - Dr. David Thompson
- **Pediatrics** - Dr. Lisa Wang
- **Gynecology** - Dr. Meera Reddy
- **Ophthalmology** - Dr. Arun Kumar
- **Psychiatry** - Dr. Kavita Singh
- **ENT (Ear, Nose, Throat)** - Dr. Suresh Iyer
- **Endocrinology** - Dr. Anjali Desai
- **Gastroenterology** (2 doctors) - Dr. James Wilson, Dr. Vikram Malhotra
- **Rheumatology** - Dr. Sunita Verma
- **Urology** - Dr. Ramesh Gupta
- **Pulmonology** - Dr. Deepa Nair


## 🔍 **Sample Queries**

```sql
-- View all doctors
SELECT * FROM doctors;

-- View recent appointments
SELECT * FROM appointments ORDER BY created_at DESC LIMIT 10;

-- Count patients
SELECT COUNT(*) as patient_count FROM patients;
```

## 🎯 **Quick Start**

1. Open browser and go to: http://localhost:8080/adminer.php
2. Enter connection details above
3. Click "Login"
4. Start exploring your database! 