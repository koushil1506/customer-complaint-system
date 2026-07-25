import React from 'react';
import { Paper, Typography, Box, Chip, Divider, Grid } from '@mui/material';
import BuildIcon from '@mui/icons-material/Build';
import VerifiedUserIcon from '@mui/icons-material/VerifiedUser';

const CAPARecommendationCard = ({ capas = [] }) => {
  if (!capas || capas.length === 0) {
    return (
      <Paper sx={{ p: 3, borderRadius: 3 }}>
        <Typography variant="body2" color="text.secondary">No CAPA recommendations generated yet.</Typography>
      </Paper>
    );
  }

  return (
    <Box display="flex" flexDirection="column" gap={2}>
      {capas.map((capa, idx) => {
        const isCorrective = capa.type?.toLowerCase().includes('corrective');
        return (
          <Paper key={idx} sx={{ p: 2.5, borderRadius: 3, borderLeft: `4px solid ${isCorrective ? '#ef4444' : '#0284c7'}` }}>
            <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
              <Box display="flex" alignItems="center" gap={1}>
                {isCorrective ? <BuildIcon color="error" /> : <VerifiedUserIcon color="primary" />}
                <Typography variant="subtitle1" fontWeight={700}>
                  {capa.type || 'Action Item'}
                </Typography>
              </Box>
              <Chip
                label={`Target: ${capa.target_days || 7} Days`}
                size="small"
                variant="outlined"
                color={isCorrective ? 'error' : 'primary'}
              />
            </Box>

            <Typography variant="body2" color="text.primary" mb={1.5} fontWeight={500}>
              {capa.action}
            </Typography>

            <Divider sx={{ my: 1 }} />
            <Typography variant="caption" color="text.secondary">
              Assigned Role Owner: <strong>{capa.owner_role || 'QA Department'}</strong>
            </Typography>
          </Paper>
        );
      })}
    </Box>
  );
};

export default CAPARecommendationCard;
