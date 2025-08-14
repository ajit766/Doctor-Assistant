-- Remove doctor_availability table if it exists
-- This table is no longer needed as we've moved to using doctors.default_schedule

-- Drop doctor_availability table if it exists
DROP TABLE IF EXISTS doctor_availability;

-- Note: This migration should be run on existing databases that still have the doctor_availability table
-- The table is no longer referenced in the application code and has been replaced by the doctors.default_schedule field 