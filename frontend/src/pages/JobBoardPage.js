import React, { useState, useEffect, useContext } from 'react'; // useContext ko import karein
import apiClient from '../api/apiClient';
import AuthContext from '../context/AuthContext'; // AuthContext ko import karein
import './JobBoardPage.css';

const JobBoardPage = () => {
    const [jobs, setJobs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const { user } = useContext(AuthContext); // Logged-in user ka data context se lein

    useEffect(() => {
        const fetchJobs = async () => {
            try {
                const response = await apiClient.get('/jobs');
                setJobs(response.data);
            } catch (err) {
                setError('Failed to fetch job postings. Please try again later.');
                console.error(err);
            } finally {
                setLoading(false);
            }
        };

        fetchJobs();
    }, []);

    const handleApply = async (jobId) => {
        // Check karein ki user logged in hai ya nahi
        if (!user) {
            alert('Please log in to apply for jobs.');
            return;
        }

        try {
            // Hardcoded ID ki jagah context se aayi user ki ID istemaal karein
            const studentId = user.userId; 
            
            const response = await apiClient.post('/applications', {
                student_id: studentId,
                job_id: jobId,
            });

            if (response.status === 201) {
                alert(`Successfully applied for job ID: ${jobId}`);
            }
        } catch (err) {
            console.error("Failed to apply:", err);
            alert("Error: Could not apply for the job. You may have already applied.");
        }
    };

    if (loading) return <p>Loading jobs...</p>;
    if (error) return <p className="error-message">{error}</p>;

    return (
        <div>
            <h1>Job & Internship Openings</h1>
            <div className="job-list">
                {jobs.length > 0 ? (
                    jobs.map(job => (
                        <div key={job.job_id} className="job-card">
                            <h3>{job.role}</h3>
                            <p className="company-name">{job.company}</p>
                            <p><strong>Eligibility:</strong> {job.eligibility || 'N/A'}</p>
                            <p><strong>Deadline:</strong> {new Date(job.deadline).toLocaleDateString()}</p>
                            <button onClick={() => handleApply(job.job_id)}>View & Apply</button>
                        </div>
                    ))
                ) : (
                    <p>No job openings at the moment. Check back later!</p>
                )}
            </div>
        </div>
    );
};

export default JobBoardPage;