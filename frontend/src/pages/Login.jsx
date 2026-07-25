import React, { useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import { Box, Paper, Typography, TextField, Button, Alert, CircularProgress, Chip } from '@mui/material';
import LockOutlinedIcon from '@mui/icons-material/LockOutlined';
import { loginUser } from '../redux/authSlice';

const Login = () => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { loading, error } = useSelector((state) => state.auth);

  const [email, setEmail] = useState('qa@pharma.com');
  const [password, setPassword] = useState('QaManager@123');

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await dispatch(loginUser({ email, password }));
    if (loginUser.fulfilled.match(res)) {
      navigate('/dashboard');
    }
  };

  const setPreset = (presetEmail, presetPass) => {
    setEmail(presetEmail);
    setPassword(presetPass);
  };

  return (
    <Box
      minHeight="100vh"
      display="flex"
      alignItems="center"
      justifyContent="center"
      sx={{
        background: 'radial-gradient(circle at 50% 50%, #1e1b4b 0%, #090d16 100%)',
        p: 2,
      }}
    >
      <Paper
        elevation={0}
        sx={{
          p: 4,
          maxWidth: 440,
          width: '100%',
          borderRadius: 4,
          backgroundColor: 'rgba(17, 24, 39, 0.85)',
          backdropFilter: 'blur(16px)',
          border: '1px solid rgba(255, 255, 255, 0.1)',
        }}
      >
        <Box textAlign="center" mb={3}>
          <Box
            width={48}
            height={48}
            borderRadius="50%"
            bgcolor="rgba(2, 132, 199, 0.15)"
            color="primary.main"
            display="flex"
            alignItems="center"
            justifyContent="center"
            mx="auto"
            mb={1.5}
          >
            <LockOutlinedIcon />
          </Box>
          <Typography variant="h5" fontWeight={800} color="primary">
            PHARMA<span style={{ color: '#8b5cf6' }}>.AI</span>
          </Typography>
          <Typography variant="body2" color="text.secondary" mt={0.5}>
            AI Customer Complaint Management System
          </Typography>
        </Box>

        {error && <Alert severity="error" sx={{ mb: 2.5, borderRadius: 2 }}>{error}</Alert>}

        <form onSubmit={handleSubmit}>
          <Box display="flex" flexDirection="column" gap={2}>
            <TextField
              label="Email Address"
              type="email"
              fullWidth
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
            <TextField
              label="Password"
              type="password"
              fullWidth
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />

            <Button
              type="submit"
              variant="contained"
              size="large"
              disabled={loading}
              sx={{ py: 1.4, mt: 1 }}
            >
              {loading ? <CircularProgress size={24} /> : 'Sign In to Workspace'}
            </Button>
          </Box>
        </form>

        <Box mt={3} pt={2} borderTop="1px solid rgba(255,255,255,0.08)">
          <Typography variant="caption" color="text.secondary" display="block" mb={1} textAlign="center">
            Demo Credentials Quick Presets:
          </Typography>
          <Box display="flex" gap={1} justifyContent="center" flexWrap="wrap">
            <Chip label="QA Manager" onClick={() => setPreset('qa@pharma.com', 'QaManager@123')} size="small" variant="outlined" clickable />
            <Chip label="Admin" onClick={() => setPreset('admin@pharma.com', 'Admin@123')} size="small" variant="outlined" clickable />
            <Chip label="Operator" onClick={() => setPreset('operator@pharma.com', 'Operator@123')} size="small" variant="outlined" clickable />
          </Box>
        </Box>
      </Paper>
    </Box>
  );
};

export default Login;
