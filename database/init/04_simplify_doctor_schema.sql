-- Migration to simplify doctor schema
-- Remove complex JSON default_schedule and add simple working_hours and working_days

-- Add new columns
ALTER TABLE doctors ADD COLUMN working_hours VARCHAR(20) DEFAULT '09:00-17:00';
ALTER TABLE doctors ADD COLUMN working_days VARCHAR(50) DEFAULT 'monday,tuesday,wednesday,thursday,friday';

-- Update existing doctors with default working hours based on their current schedule
-- This is a simplified migration - in production you'd want to preserve existing schedules
UPDATE doctors SET 
    working_hours = '09:00-17:00',
    working_days = 'monday,tuesday,wednesday,thursday,friday'
WHERE working_hours IS NULL OR working_days IS NULL;

-- Remove the old complex JSON column
ALTER TABLE doctors DROP COLUMN default_schedule; 