import React, { useState, useEffect, useContext } from 'react';
import { Link } from 'react-router-dom';
import apiClient from '../api/apiClient';
import AuthContext from '../context/AuthContext';
import { 
    Container, Typography, Table, TableBody, TableCell, 
    TableContainer, TableHead, TableRow, Paper,
    CircularProgress, Alert, Button
} from '@mui/material';

const StudentProfilePage = () => {
    const { user } = useContext(AuthContext);
    const [applications, setApplications] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    
    const studentId = user ? user.userId : null;

    const handleDownloadResume = async () => {
        if (!studentId) return;
        try {
            const response = await apiClient.get(`/students/${studentId}/resume`, {
                responseType: 'blob',
            });
            const url = window.URL.createObjectURL(new Blob([response.data]));
            const link = document.createElement('a');
            link.href = url;
            // Set the filename to .docx
            link.setAttribute('download', `${user.name}_Resume.docx`); 
            document.body.appendChild(link);
            link.click();
            link.parentNode.removeChild(link);
        } catch (err) {
            console.error("Failed to download resume:", err);
            alert("Error: Could not download resume. The backend might be busy.");
        }
    };

    useEffect(() => {
        if (!studentId) {
            setLoading(false);
            return;
        }
        const fetchMyApplications = async () => {
            try {
                const response = await apiClient.get(`/applications/student/${studentId}`);
                setApplications(response.data);
            } catch (err) {
                setError('Failed to fetch your applications.');
            } finally {
                setLoading(false);
            }
        };
        fetchMyApplications();
    }, [studentId]);

    if (!user) {
        return (
            <Container>
                <Alert severity="warning" sx={{ mt: 4 }}>
                    Please <Link to="/login">log in</Link> to view your profile.
                </Alert>
            </Container>
        );
    }

    if (loading) {
        return <Container style={{ textAlign: 'center', marginTop: '5rem' }}><CircularProgress /></Container>;
    }

    if (error) {
        return <Container><Alert severity="error">{error}</Alert></Container>;
    }

    return (
        <Container>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '2rem' }}>
                <Typography variant="h4" component="h1">
                    My Profile: Application Status
                </Typography>
                
                {/* Update the button text */}
                <Button variant="contained" color="primary" onClick={handleDownloadResume}>
                    Download Resume (Word)
                </Button>
            </div>
            
            <Typography variant="h6" gutterBottom>
                Showing applications for: <b>{user.name}</b> (ID: {studentId})
            </Typography>

            {applications.length > 0 ? (
                <TableContainer component={Paper} style={{ marginTop: '2rem' }}>
                    <Table>
                        <TableHead>
                            <TableRow>
                                <TableCell><b>Application ID</b></TableCell>
                                <TableCell><b>Company</b></TableCell> 
                                <TableCell><b>Job Role</b></TableCell> 
                                <TableCell><b>Status</b></TableCell>
                            </TableRow>
                        </TableHead>
                        <TableBody>
                            {applications.map((app) => (
                                <TableRow key={app.app_id}>
                                    <TableCell>{app.app_id}</TableCell>
                                    <TableCell>{app.company}</TableCell> 
                                    <TableCell>{app.role}</TableCell>    
                                    <TableCell>{app.status}</TableCell>
                                </TableRow>
                            ))}
                        </TableBody>
                    </Table>
                </TableContainer>
            ) : (
                <Alert severity="info" style={{ marginTop: '2rem' }}>You have not applied to any jobs yet.</Alert>
            )}
        </Container>
    );
};

export default StudentProfilePage;