import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Box, Paper, Typography, TextField, Button, Grid, MenuItem, CircularProgress, Alert
} from '@mui/material';
import CloudUploadIcon from '@mui/icons-material/CloudUpload';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';
import api from '../services/api';

const categories = ['Packaging', 'Contamination', 'Labelling', 'Efficacy', 'Physical Defect', 'Other'];

const ComplaintUpload = () => {
  const navigate = useNavigate();
  const [title, setTitle] = useState('');
  const [productName, setProductName] = useState('');
  const [batchNumber, setBatchNumber] = useState('');
  const [reporterType, setReporterType] = useState('Customer / Healthcare Provider');
  const [complainantName, setComplainantName] = useState('');
  const [complainantContact, setComplainantContact] = useState('');
  const [category, setCategory] = useState('Packaging');
  const [rawText, setRawText] = useState('');
  const [file, setFile] = useState(null);
  const [ocrText, setOcrText] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selected = e.target.files[0];
    if (selected) {
      setFile(selected);
      // Simulate live local preview label
      setOcrText(`[File loaded: ${selected.name} (${Math.round(selected.size / 1024)} KB). Server OCR will process on submission.]`);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!title || !productName || !batchNumber || !rawText) {
      setError('Please complete all required fields.');
      return;
    }

    setLoading(true);
    setError(null);

    const formData = new FormData();
    formData.append('title', title);
    formData.append('product_name', productName);
    formData.append('batch_number', batchNumber);
    formData.append('reporter_type', reporterType);
    formData.append('complainant_name', complainantName);
    formData.append('complainant_contact', complainantContact);
    formData.append('category', category);
    formData.append('raw_text', rawText);
    if (file) {
      formData.append('file', file);
    }

    try {
      const res = await api.post('/complaints', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      navigate(`/complaints/${res.data.id}`);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to submit complaint.');
      setLoading(false);
    }
  };

  return (
    <Box display="flex" flexDirection="column" gap={3} maxWidth={900} mx="auto">
      <Box>
        <Typography variant="h4" fontWeight={800}>
          Log Customer Complaint
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Upload PDF/Image or enter complaint text to trigger real-time 15-step LangGraph AI workflow.
        </Typography>
      </Box>

      {error && <Alert severity="error">{error}</Alert>}

      <Paper sx={{ p: 4, borderRadius: 4 }}>
        <form onSubmit={handleSubmit}>
          <Grid container spacing={3}>
            <Grid item xs={12}>
              <TextField
                label="Complaint Title *"
                fullWidth
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                placeholder="e.g. Blister foil seal defect on lot AMX-2026-B88"
                required
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <TextField
                label="Product Name *"
                fullWidth
                value={productName}
                onChange={(e) => setProductName(e.target.value)}
                placeholder="e.g. Amoxicillin 500mg Capsules"
                required
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <TextField
                label="Batch / Lot Number *"
                fullWidth
                value={batchNumber}
                onChange={(e) => setBatchNumber(e.target.value)}
                placeholder="e.g. AMX-2026-B88"
                required
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <TextField
                label="Initial Category"
                select
                fullWidth
                value={category}
                onChange={(e) => setCategory(e.target.value)}
              >
                {categories.map((cat) => (
                  <MenuItem key={cat} value={cat}>{cat}</MenuItem>
                ))}
              </TextField>
            </Grid>

            <Grid item xs={12} sm={6}>
              <TextField
                label="Reporter Type"
                fullWidth
                value={reporterType}
                onChange={(e) => setReporterType(e.target.value)}
              />
            </Grid>

            {/* File Upload Zone */}
            <Grid item xs={12}>
              <Box
                sx={{
                  border: '2px dashed rgba(255, 255, 255, 0.2)',
                  borderRadius: 3,
                  p: 3,
                  textAlign: 'center',
                  bgcolor: 'rgba(255, 255, 255, 0.02)',
                  cursor: 'pointer',
                  '&:hover': { borderColor: 'primary.main' },
                }}
                component="label"
              >
                <input type="file" hidden accept=".pdf,.png,.jpg,.jpeg,.txt,.eml" onChange={handleFileChange} />
                <CloudUploadIcon sx={{ fontSize: 40, color: 'primary.main', mb: 1 }} />
                <Typography variant="subtitle1" fontWeight={700}>
                  {file ? file.name : 'Drag & drop or Click to upload Complaint PDF / Image / Email'}
                </Typography>
                <Typography variant="caption" color="text.secondary">
                  Supports PDF, PNG, JPG, TXT, EML up to 15MB
                </Typography>
              </Box>
              {ocrText && (
                <Typography variant="caption" color="success.main" sx={{ mt: 1, display: 'block' }}>
                  {ocrText}
                </Typography>
              )}
            </Grid>

            <Grid item xs={12}>
              <TextField
                label="Raw Complaint Description *"
                multiline
                rows={5}
                fullWidth
                value={rawText}
                onChange={(e) => setRawText(e.target.value)}
                placeholder="Enter complete customer complaint description text here..."
                required
              />
            </Grid>

            <Grid item xs={12}>
              <Button
                type="submit"
                variant="contained"
                size="large"
                fullWidth
                disabled={loading}
                startIcon={loading ? <CircularProgress size={20} /> : <AutoAwesomeIcon />}
                sx={{ py: 1.6, fontSize: '1rem' }}
              >
                {loading ? 'Executing 15-Step LangGraph Agent Workflow...' : 'Submit & Trigger AI Processing'}
              </Button>
            </Grid>
          </Grid>
        </form>
      </Paper>
    </Box>
  );
};

export default ComplaintUpload;
