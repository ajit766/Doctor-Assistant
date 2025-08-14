#!/usr/bin/env python3
"""
Comprehensive Test Suite for Simplified Doctor Assistant System
Tests all core functionality including database, utils, and chat service
"""

import sys
import os
import json
import asyncio
from datetime import datetime, date, timedelta
from typing import Dict, Any

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__)))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.appointment import Appointment
from app.services.utils import parse_date, get_day_of_week, is_doctor_working_on_date, is_time_in_working_hours, check_slot_availability
from app.services.chat_service import ChatService
from app.services.openai_service import OpenAIService

class TestSimplifiedSystem:
    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self.db = None
        self.test_results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "errors": []
        }
    
    def setup_database(self):
        """Setup test database"""
        try:
            # Use test database URL with PyMySQL
            database_url = "mysql+pymysql://doctor_user:doctor_password@localhost:3306/doctor_assistant"
            self.engine = create_engine(database_url)
            self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
            self.db = self.SessionLocal()
            
            # Create tables
            Base.metadata.create_all(bind=self.engine)
            print("✅ Database setup completed")
            return True
        except Exception as e:
            print(f"❌ Database setup failed: {e}")
            return False
    
    def cleanup_database(self):
        """Cleanup test database"""
        try:
            if self.db:
                self.db.close()
            print("✅ Database cleanup completed")
        except Exception as e:
            print(f"❌ Database cleanup failed: {e}")
    
    def run_test(self, test_name: str, test_func):
        """Run a single test and record results"""
        self.test_results["total_tests"] += 1
        print(f"\n🧪 Running: {test_name}")
        
        try:
            result = test_func()
            if result:
                print(f"✅ PASSED: {test_name}")
                self.test_results["passed"] += 1
            else:
                print(f"❌ FAILED: {test_name}")
                self.test_results["failed"] += 1
                self.test_results["errors"].append(f"{test_name}: Test returned False")
        except Exception as e:
            print(f"❌ ERROR: {test_name} - {str(e)}")
            self.test_results["failed"] += 1
            self.test_results["errors"].append(f"{test_name}: {str(e)}")
    
    def test_parse_date(self):
        """Test date parsing utility"""
        # Valid dates
        assert parse_date("2024-01-15") == date(2024, 1, 15)
        assert parse_date("2024-12-31") == date(2024, 12, 31)
        
        # Invalid dates
        assert parse_date("invalid") is None
        assert parse_date("2024-13-01") is None
        assert parse_date("2024-01-32") is None
        
        return True
    
    def test_get_day_of_week(self):
        """Test day of week utility"""
        # Test specific dates
        assert get_day_of_week(date(2024, 1, 15)) == "monday"  # Monday
        assert get_day_of_week(date(2024, 1, 16)) == "tuesday"  # Tuesday
        assert get_day_of_week(date(2024, 1, 17)) == "wednesday"  # Wednesday
        assert get_day_of_week(date(2024, 1, 18)) == "thursday"  # Thursday
        assert get_day_of_week(date(2024, 1, 19)) == "friday"  # Friday
        assert get_day_of_week(date(2024, 1, 20)) == "saturday"  # Saturday
        assert get_day_of_week(date(2024, 1, 21)) == "sunday"  # Sunday
        
        return True
    
    def test_is_time_in_working_hours(self):
        """Test working hours validation"""
        # Create a test doctor
        doctor = Doctor()
        doctor.working_hours = "09:00-17:00"
        
        # Valid times
        assert is_time_in_working_hours(doctor, "09:00") == True
        assert is_time_in_working_hours(doctor, "12:30") == True
        assert is_time_in_working_hours(doctor, "16:59") == True
        
        # Invalid times
        assert is_time_in_working_hours(doctor, "08:59") == False
        assert is_time_in_working_hours(doctor, "17:00") == False
        assert is_time_in_working_hours(doctor, "20:00") == False
        
        # Test different working hours
        doctor.working_hours = "10:00-18:00"
        assert is_time_in_working_hours(doctor, "10:00") == True
        assert is_time_in_working_hours(doctor, "09:00") == False
        
        return True
    
    def test_is_doctor_working_on_date(self):
        """Test doctor working day validation"""
        # Create a test doctor
        doctor = Doctor()
        doctor.working_days = "monday,tuesday,wednesday,thursday,friday"
        
        # Test working days (2024-01-15 is Monday)
        monday = date(2024, 1, 15)
        tuesday = date(2024, 1, 16)
        sunday = date(2024, 1, 21)
        
        assert is_doctor_working_on_date(doctor, monday) == True
        assert is_doctor_working_on_date(doctor, tuesday) == True
        assert is_doctor_working_on_date(doctor, sunday) == False
        
        # Test different working days
        doctor.working_days = "monday,wednesday,friday"
        assert is_doctor_working_on_date(doctor, monday) == True
        assert is_doctor_working_on_date(doctor, tuesday) == False
        assert is_doctor_working_on_date(doctor, sunday) == False
        
        return True
    
    def test_database_connection(self):
        """Test database connection and basic queries"""
        try:
            # Test basic query
            doctors = self.db.query(Doctor).all()
            assert len(doctors) > 0, "No doctors found in database"
            
            # Test specific doctor query
            doctor = self.db.query(Doctor).filter(Doctor.specialty == "Cardiology").first()
            assert doctor is not None, "No cardiologist found"
            assert hasattr(doctor, 'working_hours'), "Doctor missing working_hours field"
            assert hasattr(doctor, 'working_days'), "Doctor missing working_days field"
            
            return True
        except Exception as e:
            print(f"Database test error: {e}")
            return False
    
    def test_doctor_schema(self):
        """Test that doctors have the new simplified schema"""
        try:
            doctors = self.db.query(Doctor).limit(5).all()
            
            for doctor in doctors:
                # Check required fields exist
                assert hasattr(doctor, 'id'), "Doctor missing id"
                assert hasattr(doctor, 'name'), "Doctor missing name"
                assert hasattr(doctor, 'specialty'), "Doctor missing specialty"
                assert hasattr(doctor, 'working_hours'), "Doctor missing working_hours"
                assert hasattr(doctor, 'working_days'), "Doctor missing working_days"
                
                # Check field types and values
                assert isinstance(doctor.working_hours, str), "working_hours should be string"
                assert isinstance(doctor.working_days, str), "working_days should be string"
                assert len(doctor.working_hours) > 0, "working_hours should not be empty"
                assert len(doctor.working_days) > 0, "working_days should not be empty"
                
                # Check working_hours format (HH:MM-HH:MM)
                assert "-" in doctor.working_hours, "working_hours should contain '-'"
                
                # Check working_days format (comma-separated)
                assert "," in doctor.working_days, "working_days should contain ','"
            
            return True
        except Exception as e:
            print(f"Schema test error: {e}")
            return False
    
    def test_check_slot_availability(self):
        """Test slot availability checking"""
        try:
            # Get a doctor from database
            doctor = self.db.query(Doctor).first()
            if not doctor:
                print("No doctors found for availability test")
                return False
            
            # Test availability on a working day
            test_date = date(2024, 1, 15)  # Monday
            test_time = "10:00"
            
            # Check if doctor works on Monday
            if is_doctor_working_on_date(doctor, test_date):
                # Test availability
                is_available = check_slot_availability(self.db, doctor.id, test_date, test_time)
                assert isinstance(is_available, bool), "Availability should return boolean"
                
                # Test invalid time
                invalid_time = "25:00"
                is_invalid = check_slot_availability(self.db, doctor.id, test_date, invalid_time)
                assert is_invalid == False, "Invalid time should return False"
            
            return True
        except Exception as e:
            print(f"Availability test error: {e}")
            return False
    
    def test_chat_service_initialization(self):
        """Test ChatService initialization"""
        try:
            chat_service = ChatService(self.db)
            assert chat_service is not None, "ChatService should be created"
            assert hasattr(chat_service, 'db'), "ChatService should have db attribute"
            assert hasattr(chat_service, 'openai_service'), "ChatService should have openai_service"
            
            return True
        except Exception as e:
            print(f"ChatService test error: {e}")
            return False
    
    def test_openai_service_functions(self):
        """Test OpenAI service function definitions"""
        try:
            openai_service = OpenAIService()
            functions = openai_service.get_available_functions()
            
            # Check we have exactly 3 functions
            assert len(functions) == 3, f"Expected 3 functions, got {len(functions)}"
            
            # Check function names
            function_names = [f['name'] for f in functions]
            expected_names = ['get_doctor_info', 'check_availability', 'book_appointment']
            
            for name in expected_names:
                assert name in function_names, f"Missing function: {name}"
            
            # Check function structure
            for func in functions:
                assert 'name' in func, "Function missing name"
                assert 'description' in func, "Function missing description"
                assert 'parameters' in func, "Function missing parameters"
            
            return True
        except Exception as e:
            print(f"OpenAI service test error: {e}")
            return False
    
    def test_get_doctor_info_function(self):
        """Test get_doctor_info function logic"""
        try:
            chat_service = ChatService(self.db)
            
            # Test getting all specialties
            result = chat_service._get_doctor_info({})
            assert result['found'] == True, "Should find specialties"
            assert 'specialties' in result, "Should return specialties list"
            assert len(result['specialties']) > 0, "Should have specialties"
            
            # Test getting doctors by specialty
            result = chat_service._get_doctor_info({'specialty': 'Cardiology'})
            assert 'found' in result, "Should have found field"
            if result['found']:
                assert 'doctors' in result, "Should return doctors list"
                assert 'count' in result, "Should return count"
            
            # Test specialty not found
            result = chat_service._get_doctor_info({'specialty': 'NonExistentSpecialty'})
            assert result['found'] == False, "Should not find non-existent specialty"
            
            return True
        except Exception as e:
            print(f"get_doctor_info test error: {e}")
            return False
    
    def test_check_availability_function(self):
        """Test check_availability function logic"""
        try:
            chat_service = ChatService(self.db)
            
            # Get a doctor
            doctor = self.db.query(Doctor).first()
            if not doctor:
                print("No doctors found for availability test")
                return False
            
            # Test valid availability check
            test_date = "2024-01-15"
            test_time = "10:00"
            
            result = chat_service._check_availability({
                'doctor_id': doctor.id,
                'date': test_date,
                'time': test_time
            })
            
            assert 'available' in result, "Should have available field"
            assert isinstance(result['available'], bool), "Available should be boolean"
            assert result['doctor_id'] == doctor.id, "Should return correct doctor_id"
            assert result['date'] == test_date, "Should return correct date"
            assert result['time'] == test_time, "Should return correct time"
            
            # Test invalid date
            result = chat_service._check_availability({
                'doctor_id': doctor.id,
                'date': 'invalid-date',
                'time': test_time
            })
            
            assert result['available'] == False, "Invalid date should return False"
            assert 'error' in result, "Should have error field"
            
            return True
        except Exception as e:
            print(f"check_availability test error: {e}")
            return False
    
    def test_book_appointment_function(self):
        """Test book_appointment function logic"""
        try:
            chat_service = ChatService(self.db)
            
            # Get a doctor and patient
            doctor = self.db.query(Doctor).first()
            patient = self.db.query(Patient).first()
            
            if not doctor or not patient:
                print("No doctors or patients found for booking test")
                return False
            
            # Test booking with valid data
            test_date = "2024-01-15"
            test_time = "10:00"
            
            # First check if slot is available
            is_available = check_slot_availability(self.db, doctor.id, date(2024, 1, 15), test_time)
            
            if is_available:
                result = chat_service._book_appointment({
                    'doctor_id': doctor.id,
                    'date': test_date,
                    'time': test_time,
                    'symptoms': 'Test symptoms'
                }, patient.id)
                
                assert 'success' in result, "Should have success field"
                if result['success']:
                    assert 'appointment_id' in result, "Should return appointment_id"
                    assert 'message' in result, "Should return message"
                else:
                    assert 'error' in result, "Should have error field"
            
            return True
        except Exception as e:
            print(f"book_appointment test error: {e}")
            return False
    
    def test_scenario_1_direct_booking(self):
        """Test Scenario 1: Direct appointment booking"""
        try:
            chat_service = ChatService(self.db)
            
            # Get a doctor and patient
            doctor = self.db.query(Doctor).first()
            patient = self.db.query(Patient).first()
            
            if not doctor or not patient:
                print("No doctors or patients found for scenario test")
                return False
            
            # Test the conversation flow
            conversation_history = []
            
            # User asks for appointment
            message1 = f"Hi can I have an appointment with {doctor.name}"
            result1 = asyncio.run(chat_service.process_message(message1, conversation_history, patient.id))
            assert 'response' in result1, "Should return response"
            
            # Add to conversation history
            conversation_history.append({"role": "user", "content": message1})
            conversation_history.append({"role": "assistant", "content": result1['response']})
            
            # User provides date and time
            message2 = "I would like to meet him tomorrow at 10 AM"
            result2 = asyncio.run(chat_service.process_message(message2, conversation_history, patient.id))
            assert 'response' in result2, "Should return response"
            
            return True
        except Exception as e:
            print(f"Scenario 1 test error: {e}")
            return False
    
    def test_scenario_2_specialty_search(self):
        """Test Scenario 2: Specialty-based search"""
        try:
            chat_service = ChatService(self.db)
            patient = self.db.query(Patient).first()
            
            if not patient:
                print("No patients found for scenario test")
                return False
            
            # Test specialty search
            conversation_history = []
            message = "I have been having these rashes for the past few days. Would like to meet a doctor, could you help"
            
            result = asyncio.run(chat_service.process_message(message, conversation_history, patient.id))
            assert 'response' in result, "Should return response"
            
            return True
        except Exception as e:
            print(f"Scenario 2 test error: {e}")
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("🚀 Starting Comprehensive Tests for Simplified Doctor Assistant System")
        print("=" * 80)
        
        # Setup
        if not self.setup_database():
            print("❌ Cannot run tests without database setup")
            return
        
        # Utility Tests
        print("\n📋 UTILITY FUNCTION TESTS")
        print("-" * 40)
        self.run_test("Date Parsing", self.test_parse_date)
        self.run_test("Day of Week", self.test_get_day_of_week)
        self.run_test("Working Hours Validation", self.test_is_time_in_working_hours)
        self.run_test("Working Day Validation", self.test_is_doctor_working_on_date)
        
        # Database Tests
        print("\n🗄️ DATABASE TESTS")
        print("-" * 40)
        self.run_test("Database Connection", self.test_database_connection)
        self.run_test("Doctor Schema", self.test_doctor_schema)
        self.run_test("Slot Availability", self.test_check_slot_availability)
        
        # Service Tests
        print("\n⚙️ SERVICE TESTS")
        print("-" * 40)
        self.run_test("ChatService Initialization", self.test_chat_service_initialization)
        self.run_test("OpenAI Service Functions", self.test_openai_service_functions)
        
        # Function Tests
        print("\n🔧 FUNCTION TESTS")
        print("-" * 40)
        self.run_test("get_doctor_info Function", self.test_get_doctor_info_function)
        self.run_test("check_availability Function", self.test_check_availability_function)
        self.run_test("book_appointment Function", self.test_book_appointment_function)
        
        # Scenario Tests
        print("\n🎭 SCENARIO TESTS")
        print("-" * 40)
        self.run_test("Scenario 1: Direct Booking", self.test_scenario_1_direct_booking)
        self.run_test("Scenario 2: Specialty Search", self.test_scenario_2_specialty_search)
        
        # Cleanup
        self.cleanup_database()
        
        # Results
        print("\n" + "=" * 80)
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 80)
        print(f"Total Tests: {self.test_results['total_tests']}")
        print(f"Passed: {self.test_results['passed']}")
        print(f"Failed: {self.test_results['failed']}")
        print(f"Success Rate: {(self.test_results['passed'] / self.test_results['total_tests'] * 100):.1f}%")
        
        if self.test_results['errors']:
            print(f"\n❌ ERRORS:")
            for error in self.test_results['errors']:
                print(f"  - {error}")
        
        if self.test_results['failed'] == 0:
            print("\n🎉 ALL TESTS PASSED! The simplified system is working correctly.")
        else:
            print(f"\n⚠️ {self.test_results['failed']} tests failed. Please review the errors above.")
        
        return self.test_results

def main():
    """Main test runner"""
    tester = TestSimplifiedSystem()
    results = tester.run_all_tests()
    
    # Save results to file
    with open('test_results_simplified.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Test results saved to: test_results_simplified.json")

if __name__ == "__main__":
    main() 