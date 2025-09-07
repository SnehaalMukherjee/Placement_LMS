import React, { useState, useEffect } from 'react';
import apiClient from '../api/apiClient';
import { 
    Container, Typography, Table, TableBody, TableCell, 
    TableContainer, TableHead, TableRow, Paper,
    CircularProgress, Alert
} from '@mui/material';

const AllStudentsPage = () => {
    const [students, setStudents] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchStudents = async () => {
            try {
                // Naye '/students' endpoint ko call karein
                const response = await apiClient.get('/students');
                setStudents(response.data);
            } catch (err) {
                setError('Failed to fetch students. Only admins can view this page.');
                console.error(err);
            } finally {
                setLoading(false);
            }
        };

        fetchStudents();
    }, []);

    if (loading) return <Container style={{ textAlign: 'center', marginTop: '5rem' }}><CircularProgress /></Container>;
    if (error) return <Container><Alert severity="error">{error}</Alert></Container>;

    return (
        <Container>
            <Typography variant="h4" component="h1" gutterBottom style={{ marginTop: '2rem' }}>
                All Registered Students
            </Typography>
            <TableContainer component={Paper}>
                <Table>
                    <TableHead>
                        <TableRow>
                            <TableCell><b>Student ID</b></TableCell>
                            <TableCell><b>Name</b></TableCell>
                            <TableCell><b>Email</b></TableCell>
                        </TableRow>
                    </TableHead>
                    <TableBody>
                        {students.map((student) => (
                            <TableRow key={student.user_id}>
                                <TableCell>{student.user_id}</TableCell>
                                <TableCell>{student.name}</TableCell>
                                <TableCell>{student.email}</TableCell>
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </TableContainer>
        </Container>
    );
};

export default AllStudentsPage;