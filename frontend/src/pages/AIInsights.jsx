import React from 'react';
import { Box, Paper, Typography, Grid, Chip } from '@mui/material';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';

const AIInsights = () => {
  return (
    <Box display="flex" flexDirection="column" gap={3}>
      <Box>
        <Typography variant="h4" fontWeight={800} display="flex" alignItems="center" gap={1.5}>
          <AutoAwesomeIcon color="secondary" /> System-wide AI Insights
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Automated Pattern Recognition & Cross-Complaint Root Cause Clustering
        </Typography>
      </Box>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3, borderRadius: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={1.5}>
              🔥 Frequent Root Cause Factors (Ishikawa 6M)
            </Typography>
            <Typography variant="body2" color="text.secondary" paragraph>
              AI synthesis across historical complaints highlights recurring packaging seal degradation on Line 3.
            </Typography>
            <Box display="flex" gap={1} flexWrap="wrap">
              <Chip label="Machine Sealing Temp (42%)" color="error" />
              <Chip label="Vendor Foil Thickness (28%)" color="warning" />
              <Chip label="Line Clearance SOP (18%)" color="info" />
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3, borderRadius: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={1.5}>
              🧠 Groq Model Performance Summary
            </Typography>
            <Typography variant="body2" color="text.secondary" paragraph>
              Current Active Model: <strong>gemma2-9b-it</strong> (Avg Latency: 1.2s per node).
            </Typography>
            <Chip label="Accuracy: 94.2%" color="success" sx={{ mr: 1 }} />
            <Chip label="Zero Compliance Drift" color="primary" />
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default AIInsights;
