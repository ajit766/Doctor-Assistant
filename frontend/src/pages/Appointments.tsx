import React from 'react';
import { useAuth } from '../hooks/useAuth';
import Loading from '../components/common/Loading';

const Appointments: React.FC = () => {
  const { user, loading } = useAuth();

  if (loading) {
    return <Loading text="Loading appointments..." />;
  }

  if (!user) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Please log in to view appointments</h2>
        <p className="text-gray-600">You need to be authenticated to access your appointments.</p>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Appointments</h1>
        <p className="text-gray-600">Manage your healthcare appointments</p>
      </div>

      {/* Quick Actions */}
      <div className="card mb-8">
        <div className="flex flex-col sm:flex-row gap-4">
          <button className="btn-primary">
            <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            Book New Appointment
          </button>
          <button className="btn-secondary">
            <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
            </svg>
            Find Doctors
          </button>
          <button className="btn-secondary">
            <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
            View Calendar
          </button>
        </div>
      </div>

      {/* Appointment Tabs */}
      <div className="card">
        <div className="border-b border-gray-200 mb-6">
          <nav className="-mb-px flex space-x-8">
            <button className="border-b-2 border-primary-500 text-primary-600 py-2 px-1 text-sm font-medium">
              Upcoming
            </button>
            <button className="border-b-2 border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 py-2 px-1 text-sm font-medium">
              Past
            </button>
            <button className="border-b-2 border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 py-2 px-1 text-sm font-medium">
              Cancelled
            </button>
          </nav>
        </div>

        {/* Sample Appointments */}
        <div className="space-y-4">
          {/* Appointment 1 */}
          <div className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
            <div className="flex flex-col md:flex-row md:items-center md:justify-between">
              <div className="flex items-start space-x-4">
                <div className="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center flex-shrink-0">
                  <svg className="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">Dr. Sarah Johnson</h3>
                  <p className="text-gray-600">Cardiology</p>
                  <p className="text-sm text-gray-500">Tomorrow at 2:00 PM</p>
                  <p className="text-sm text-gray-500">Symptoms: Chest pain, shortness of breath</p>
                </div>
              </div>
              <div className="flex flex-col sm:flex-row gap-2 mt-4 md:mt-0">
                <button className="btn-primary text-sm">Reschedule</button>
                <button className="btn-secondary text-sm">Cancel</button>
              </div>
            </div>
          </div>

          {/* Appointment 2 */}
          <div className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
            <div className="flex flex-col md:flex-row md:items-center md:justify-between">
              <div className="flex items-start space-x-4">
                <div className="w-12 h-12 bg-secondary-100 rounded-full flex items-center justify-center flex-shrink-0">
                  <svg className="w-6 h-6 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">Dr. Michael Chen</h3>
                  <p className="text-gray-600">Dermatology</p>
                  <p className="text-sm text-gray-500">Friday, Dec 15 at 10:30 AM</p>
                  <p className="text-sm text-gray-500">Symptoms: Skin rash, itching</p>
                </div>
              </div>
              <div className="flex flex-col sm:flex-row gap-2 mt-4 md:mt-0">
                <button className="btn-primary text-sm">Reschedule</button>
                <button className="btn-secondary text-sm">Cancel</button>
              </div>
            </div>
          </div>

          {/* Appointment 3 */}
          <div className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
            <div className="flex flex-col md:flex-row md:items-center md:justify-between">
              <div className="flex items-start space-x-4">
                <div className="w-12 h-12 bg-yellow-100 rounded-full flex items-center justify-center flex-shrink-0">
                  <svg className="w-6 h-6 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">Dr. Emily Rodriguez</h3>
                  <p className="text-gray-600">Orthopedics</p>
                  <p className="text-sm text-gray-500">Monday, Dec 18 at 3:15 PM</p>
                  <p className="text-sm text-gray-500">Symptoms: Knee pain, limited mobility</p>
                </div>
              </div>
              <div className="flex flex-col sm:flex-row gap-2 mt-4 md:mt-0">
                <button className="btn-primary text-sm">Reschedule</button>
                <button className="btn-secondary text-sm">Cancel</button>
              </div>
            </div>
          </div>
        </div>

        {/* Empty State */}
        <div className="text-center py-12 hidden">
          <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg className="w-8 h-8 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
          </div>
          <h3 className="text-lg font-medium text-gray-900 mb-2">No appointments found</h3>
          <p className="text-gray-600 mb-4">You don't have any upcoming appointments.</p>
          <button className="btn-primary">Book Your First Appointment</button>
        </div>
      </div>
    </div>
  );
};

export default Appointments; 