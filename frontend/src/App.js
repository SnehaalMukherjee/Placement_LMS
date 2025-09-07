import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import JobBoardPage from './pages/JobBoardPage';
import AdminDashboardPage from './pages/AdminDashboardPage';
import StudentProfilePage from './pages/StudentProfilePage';
import LoginPage from './pages/LoginPage';
import AllStudentsPage from './pages/AllStudentsPage';
import RegisterPage from './pages/RegisterPage';
import CreateJobPage from './pages/CreateJobPage';

function App() {
  return (
    <div>
      <Navbar />
      <main className="container">
        <Routes>
          {/* Default page ko JobBoardPage set kar rahe hain */}
          <Route path="/" element={<JobBoardPage />} /> 
          <Route path="/jobs" element={<JobBoardPage />} />
          <Route path="/admin" element={<AdminDashboardPage />} /> 
          <Route path="/profile" element={<StudentProfilePage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route path="/all-students" element={<AllStudentsPage />} />
          <Route path="/create-job" element={<CreateJobPage />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;