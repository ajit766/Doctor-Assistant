export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
  timestamp?: Date;
}

export interface ChatRequest {
  message: string;
  conversation_history: ChatMessage[];
  patient_id: number;
}

export interface ChatResponse {
  response: string;
  function_called?: string;
  function_result?: any;
  timestamp: Date;
}

export interface DoctorInfo {
  id: number;
  name: string;
  specialty: string;
  qualifications?: string;
  experience_years?: number;
  languages?: string;
  next_available?: string;
}

export interface AvailabilityCheck {
  available: boolean;
  slot?: string;
  reason?: string;
  alternatives?: Array<{
    time: string;
    available: boolean;
  }>;
}

export interface AppointmentBooking {
  success: boolean;
  appointment_id?: number;
  doctor_name?: string;
  date?: string;
  time?: string;
  confirmation_message?: string;
  error?: string;
  alternatives?: Array<{
    time: string;
    available: boolean;
  }>;
}

export interface PatientInfo {
  id: number;
  name: string;
  email: string;
  phone?: string;
} 