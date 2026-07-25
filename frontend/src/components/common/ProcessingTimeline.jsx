import React from 'react';
import { Box, Typography, Paper, Grid } from '@mui/material';
import CheckCircleIcon from '@mui/icons-material/CheckCircle';

const steps = [
  { key: 'ocr', label: 'OCR Extraction' },
  { key: 'text_cleaning', label: 'Text Cleaning' },
  { key: 'validation', label: 'Validation' },
  { key: 'embedding_generation', label: 'Embedding Generation' },
  { key: 'duplicate_search', label: 'Duplicate Search' },
  { key: 'summarization', label: 'Summary Agent' },
  { key: 'classification', label: 'Classification' },
  { key: 'risk_assessment', label: 'Risk Rating' },
  { key: 'root_cause', label: '6M Root Cause' },
  { key: 'capa_recommendation', label: 'CAPA Recommendation' },
  { key: 'completeness_check', label: 'Completeness Check' },
  { key: 'investigation_questions', label: 'Investigation Questions' },
  { key: 'status_recommendation', label: 'Status Recommendation' },
];

const ProcessingTimeline = ({ timeline = {} }) => {
  return (
    <Paper p={3} sx={{ p: 2.5, borderRadius: 3, mb: 3 }}>
      <Typography variant="h6" gutterBottom fontWeight={700}>
        ⚡ LangGraph Agent Execution Timeline
      </Typography>
      <Grid container spacing={1.5} mt={1}>
        {steps.map((step) => {
          const timestamp = timeline[step.key];
          const isDone = !!timestamp;
          return (
            <Grid item xs={12} sm={6} md={4} lg={3} key={step.key}>
              <Box
                display="flex"
                alignItems="center"
                gap={1}
                p={1}
                borderRadius={2}
                sx={{
                  backgroundColor: isDone ? 'rgba(16, 185, 129, 0.08)' : 'rgba(255, 255, 255, 0.03)',
                  border: isDone ? '1px solid rgba(16, 185, 129, 0.2)' : '1px solid rgba(255, 255, 255, 0.05)',
                }}
              >
                <CheckCircleIcon sx={{ color: isDone ? '#10b981' : '#6b7280', fontSize: 18 }} />
                <Box>
                  <Typography variant="caption" display="block" fontWeight={700} color={isDone ? 'text.primary' : 'text.secondary'}>
                    {step.label}
                  </Typography>
                  <Typography variant="caption" color="text.secondary" style={{ fontSize: '0.65rem' }}>
                    {timestamp ? new Date(timestamp).toLocaleTimeString() : 'Pending'}
                  </Typography>
                </Box>
              </Box>
            </Grid>
          );
        })}
      </Grid>
    </Paper>
  );
};

export default ProcessingTimeline;
