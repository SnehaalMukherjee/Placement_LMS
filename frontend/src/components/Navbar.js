import React, { useContext } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import AuthContext from '../context/AuthContext';
import { AppBar, Toolbar, Typography, Button, Box } from '@mui/material';

const Navbar = () => {
    const { user, logout } = useContext(AuthContext);
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    const renderLinks = () => {
        if (user) {
            // Agar user ADMIN hai
            if (user.role === 'admin') {
                return (
                    <>
                        <Button color="inherit" component={Link} to="/all-students">
                            All Students
                        </Button>
                        <Button color="inherit" component={Link} to="/register">
                            Add Student
                        </Button>
                        <Button color="inherit" component={Link} to="/create-job">
                            Post Job
                        </Button>
                    </>
                );
            }
            // Agar user STUDENT hai
            else {
                return (
                    <>
                        <Button color="inherit" component={Link} to="/jobs">
                            Job Board
                        </Button>
                        <Button color="inherit" component={Link} to="/profile">
                            My Profile
                        </Button>
                    </>
                );
            }
        }
        // Agar user LOGGED OUT hai
        return null;
    };

    return (
        <AppBar position="static" style={{ backgroundColor: '#ffffff', color: '#333' }}>
            <Toolbar>
                <Typography variant="h6" component={Link} to="/" sx={{ flexGrow: 1, textDecoration: 'none', color: 'inherit' }}>
                    Placement Cell
                </Typography>
                
                {renderLinks()}

                <Box sx={{ marginLeft: 'auto' }}>
                    {user ? (
                        <>
                            <Typography component="span" sx={{ margin: '0 1rem', verticalAlign: 'middle' }}>
                                Hello, {user.name} ({user.role})
                            </Typography>
                            <Button color="inherit" variant="outlined" onClick={handleLogout}>
                                Logout
                            </Button>
                        </>
                    ) : (
                        <Button color="inherit" variant="outlined" component={Link} to="/login">
                            Login
                        </Button>
                    )}
                </Box>
            </Toolbar>
        </AppBar>
    );
};

export default Navbar;