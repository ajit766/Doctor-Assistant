from datetime import datetime, date, time
from typing import Optional
from sqlalchemy.orm import Session
from app.models.doctor import Doctor
from app.models.appointment import Appointment

def parse_date(date_string: str) -> Optional[date]:
    """
    Parse a date string in YYYY-MM-DD format to a date object
    """
    try:
        return datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        return None

def get_day_of_week(date_obj: date) -> str:
    """
    Get the day of week as a string
    """
    days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
    return days[date_obj.weekday()]

def is_doctor_working_on_date(doctor: Doctor, check_date: date) -> bool:
    """
    Check if a doctor is working on a specific date
    """
    if not doctor.working_days:
        return False
    
    day_of_week = get_day_of_week(check_date)
    working_days = [day.strip().lower() for day in doctor.working_days.split(',')]
    return day_of_week in working_days

def is_time_in_working_hours(doctor: Doctor, check_time: str) -> bool:
    """
    Check if a time is within doctor's working hours
    """
    if not doctor.working_hours:
        return False
    
    try:
        start_time, end_time = doctor.working_hours.split('-')
        check_time_obj = datetime.strptime(check_time, "%H:%M").time()
        start_time_obj = datetime.strptime(start_time, "%H:%M").time()
        end_time_obj = datetime.strptime(end_time, "%H:%M").time()
        
        return start_time_obj <= check_time_obj < end_time_obj
    except (ValueError, AttributeError):
        return False

def check_slot_availability(db: Session, doctor_id: int, check_date: date, check_time: str) -> bool:
    """
    Check if a specific time slot is available for a doctor
    """
    # Get doctor
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        return False
    
    # Check if doctor is working on this date
    if not is_doctor_working_on_date(doctor, check_date):
        return False
    
    # Check if time is within working hours
    if not is_time_in_working_hours(doctor, check_time):
        return False
    
    # Check for existing appointments
    try:
        check_time_obj = datetime.strptime(check_time, "%H:%M").time()
    except ValueError:
        return False
    
    existing_appointment = db.query(Appointment).filter(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_date == check_date,
        Appointment.appointment_time == check_time_obj,
        Appointment.status.in_(["scheduled", "completed"])
    ).first()
    
    return existing_appointment is None 