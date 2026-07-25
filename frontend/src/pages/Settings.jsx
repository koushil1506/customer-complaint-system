import React from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { Box, Paper, Typography, MenuItem, Select, FormControl, InputLabel, Switch, FormControlLabel } from '@mui/material';
import { toggleTheme } from '../redux/themeSlice';
import { setSelectedModel } from '../redux/analysisSlice';

const Settings = () => {
  const dispatch = useDispatch();
  const { mode } = useSelector((state) => state.theme);
  const { model, availableModels } = useSelector((state) => state.analysis);
  const { user } = useSelector((state) => state.auth);

  return (
    <Box display="flex" flexDirection="column" gap={3} maxWidth={700}>
      <Box>
        <Typography variant="h4" fontWeight={800}>
          Workspace Settings
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Configure AI Inference Model & UI Theme Preferences
        </Typography>
      </Box>

      <Paper sx={{ p: 3, borderRadius: 3, display: 'flex', flexDirection: 'column', gap: 3 }}>
        <Typography variant="h6" fontWeight={700}>
          🤖 AI LLM Model Selection (Groq API)
        </Typography>
        <FormControl fullWidth>
          <InputLabel>Active Groq Model</InputLabel>
          <Select
            value={model}
            label="Active Groq Model"
            onChange={(e) => dispatch(setSelectedModel(e.target.value))}
          >
            {availableModels.map((m) => (
              <MenuItem key={m} value={m}>
                {m} {m === 'gemma2-9b-it' ? '(Default High Speed)' : '(Versatile Deep Reasoning)'}
              </MenuItem>
            ))}
          </Select>
        </FormControl>

        <Typography variant="h6" fontWeight={700} pt={2} borderTop="1px solid rgba(255,255,255,0.08)">
          🎨 Interface Preferences
        </Typography>
        <FormControlLabel
          control={<Switch checked={mode === 'dark'} onChange={() => dispatch(toggleTheme())} />}
          label={`Dark Mode (${mode === 'dark' ? 'Enabled' : 'Disabled'})`}
        />

        <Typography variant="h6" fontWeight={700} pt={2} borderTop="1px solid rgba(255,255,255,0.08)">
          👤 User Profile
        </Typography>
        <Typography variant="body2"><strong>Name:</strong> {user?.full_name}</Typography>
        <Typography variant="body2"><strong>Email:</strong> {user?.email}</Typography>
        <Typography variant="body2"><strong>Role:</strong> {user?.role}</Typography>
        <Typography variant="body2"><strong>Department:</strong> {user?.department}</Typography>
      </Paper>
    </Box>
  );
};

export default Settings;
