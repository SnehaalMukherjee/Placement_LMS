import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import apiClient from '../api/apiClient';
import { Container, Box, Typography, TextField, Button, Alert } from '@mui/material';

const CreateJobPage = () => {
    const [jobDetails, setJobDetails] = useState({
        company: '',
        role: '',
        description: '',
        eligibility: '',
        deadline: '',
    });
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const navigate = useNavigate();

    const handleChange = (e) => {
        setJobDetails({
            ...jobDetails,
            [e.target.name]: e.target.value,
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setSuccess('');
        try {
            // Ensure deadline is in the correct format for MySQL DATETIME
            const formattedDeadline = `${jobDetails.deadline}T00:00:00`;
            const response = await apiClient.post('/jobs', { ...jobDetails, deadline: formattedDeadline });
            if (response.status === 201) {
                setSuccess('Job created successfully! Redirecting to Job Board...');
                setTimeout(() => navigate('/jobs'), 2000);
            }
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to create job.');
            console.error(err);
        }
    };

    return (
        <Container maxWidth="sm">
            <Box sx={{ marginTop: 4 }}>
                <Typography component="h1" variant="h4" align="center">
                    Post a New Job
                </Typography>
                <Box component="form" onSubmit={handleSubmit} sx={{ mt: 3 }}>
                    <TextField
                        margin="normal" required fullWidth label="Company Name"
                        name="company" value={jobDetails.company} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" required fullWidth label="Job Role"
                        name="role" value={jobDetails.role} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" fullWidth label="Job Description" multiline rows={4}
                        name="description" value={jobDetails.description} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" required fullWidth label="Eligibility Criteria"
                        name="eligibility" value={jobDetails.eligibility} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" required fullWidth name="deadline"
                        label="Application Deadline" type="date" InputLabelProps={{ shrink: true }}
                        value={jobDetails.deadline} onChange={handleChange}
                    />
                    {error && <Alert severity="error" sx={{ mt: 2 }}>{error}</Alert>}
                    {success && <Alert severity="success" sx={{ mt: 2 }}>{success}</Alert>}
                    <Button type="submit" fullWidth variant="contained" sx={{ mt: 3, mb: 2 }}>
                        Create Job
                    </Button>
                </Box>
            </Box>
        </Container>
    );
};

export default CreateJobPage;