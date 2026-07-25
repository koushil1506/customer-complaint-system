import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Paper, Typography, Button } from '@mui/material';

const NotFound = () => {
  const navigate = useNavigate();

  return (
    <Box minHeight="70vh" display="flex" alignItems="center" justifyContent="center">
      <Paper sx={{ p: 5, textAlign: 'center', borderRadius: 4, maxWidth: 450 }}>
        <Typography variant="h1" fontWeight={800} color="primary">404</Typography>
        <Typography variant="h5" fontWeight={700} my={1}>Page Not Found</Typography>
        <Typography variant="body2" color="text.secondary" mb={3}>
          The complaint record or page resource you requested does not exist.
        </Typography>
        <Button variant="contained" onClick={() => navigate('/dashboard')}>
          Back to Dashboard
        </Button>
      </Paper>
    </Box>
  );
};

export default NotFound;
