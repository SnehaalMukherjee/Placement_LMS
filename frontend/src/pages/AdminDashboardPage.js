import React from 'react';
import { useState, useEffect } from 'react';
import apiClient from '../api/apiClient';

// MUI Components ko import karein
import { 
    Table, 
    TableBody, 
    TableCell, 
    TableContainer, 
    TableHead, 
    TableRow, 
    Paper, 
    Typography,
    Container,
    CircularProgress,
    Alert 
} from '@mui/material';

const AdminDashboardPage = () => {
    const [applications, setApplications] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchApplications = async () => {
            try {
                const response = await apiClient.get('/applications');
                setApplications(response.data);
            } catch (err) {
                setError('Failed to fetch applications.');
                console.error(err);
            } finally {
                setLoading(false);
            }
        };

        fetchApplications();
    }, []);

    // Loading state ke liye ek spinner dikhayein
    if (loading) {
        return (
            <Container style={{ textAlign: 'center', marginTop: '5rem' }}>
                <CircularProgress />
            </Container>
        );
    }

    // Error state ke liye ek Alert box dikhayein
    if (error) {
        return (
            <Container>
                <Alert severity="error">{error}</Alert>
            </Container>
        );
    }

    return (
        <Container>
            <Typography variant="h4" component="h1" gutterBottom style={{ marginTop: '2rem' }}>
                Admin Dashboard: All Applications
            </Typography>
            
            {applications.length > 0 ? (
                <TableContainer component={Paper}>
                    <Table>
                        <TableHead>
                            <TableRow>
                                <TableCell><b>Application ID</b></TableCell>
                                <TableCell><b>Student ID</b></TableCell>
                                <TableCell><b>Job ID</b></TableCell>
                                <TableCell><b>Status</b></TableCell>
                            </TableRow>
                        </TableHead>
                        <TableBody>
                            {applications.map((app) => (
                                <TableRow key={app.app_id}>
                                    <TableCell>{app.app_id}</TableCell>
                                    <TableCell>{app.student_id}</TableCell>
                                    <TableCell>{app.job_id}</TableCell>
                                    <TableCell>{app.status}</TableCell>
                                </TableRow>
                            ))}
                        </TableBody>
                    </Table>
                </TableContainer>
            ) : (
                <Alert severity="info" style={{ marginTop: '2rem' }}>No applications found.</Alert>
            )}
        </Container>
    );
};

export default AdminDashboardPage;