import React from 'react';
import { Box, Typography, LinearProgress } from '@mui/material';

const ConfidenceBadge = ({ score = 0.85 }) => {
  const percent = Math.round(score * 100);
  const color = percent >= 85 ? '#10b981' : percent >= 70 ? '#f59e0b' : '#ef4444';

  return (
    <Box display="flex" alignItems="center" gap={1.5}>
      <Typography variant="body2" fontWeight={600} style={{ color }}>
        AI Confidence: {percent}%
      </Typography>
      <Box width={80}>
        <LinearProgress
          variant="determinate"
          value={percent}
          sx={{
            height: 6,
            borderRadius: 3,
            backgroundColor: 'rgba(255, 255, 255, 0.1)',
            '& .MuiLinearProgress-bar': { backgroundColor: color },
          }}
        />
      </Box>
    </Box>
  );
};

export default ConfidenceBadge;
