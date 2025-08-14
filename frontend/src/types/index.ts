// Doctor types
export interface Doctor {
  id: number;
  name: string;
  specialty: string;
  email: string;
  phone: string;
  default_schedule: DoctorSchedule;
  created_at: string;
}

export interface DoctorSchedule {
  weekly_schedule: {
    [key: string]: {
      available: boolean;
      slots: TimeSlot[];
    };
  };
  appointment_duration: number;
}

export interface TimeSlot {
  start: string;
  end: string;
}

// Patient types
export interface Patient {
  id: number;
  name: string;
  email: string;
  phone: string;
  date_of_birth: string;
  created_at: string;
}

// Appointment types
export interface Appointment {
  id: number;
  doctor_id: number;
  patient_id: number;
  appointment_date: string;
  appointment_time: string;
  symptoms: string;
  status: 'scheduled' | 'completed' | 'cancelled';
  created_at: string;
  doctor?: Doctor;
  patient?: Patient;
}

// Availability types
export interface DoctorAvailability {
  id: number;
  doctor_id: number;
  date: string;
  time_slots: AvailabilitySlot[];
  is_available: boolean;
}

export interface AvailabilitySlot {
  start: string;
  end: string;
  status: 'available' | 'booked' | 'unavailable';
  patient_id?: number;
}

// Chat types
export interface ChatSession {
  id: number;
  patient_id: number;
  session_name: string;
  created_at: string;
  updated_at: string;
  messages: ChatMessage[];
}

export interface ChatMessage {
  id: number;
  session_id: number;
  sender_type: 'patient' | 'ai';
  message: string;
  created_at: string;
}

// Auth types
export interface User {
  id: number;
  name: string;
  email: string;
  phone?: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  name: string;
  email: string;
  password: string;
  phone?: string;
}

// API Response types
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  message?: string;
  error?: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  per_page: number;
  total_pages: number;
} 