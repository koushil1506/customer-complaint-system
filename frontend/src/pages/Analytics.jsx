import React, { useEffect, useState } from 'react';
import { Box, Paper, Typography, Grid, Chip } from '@mui/material';
import api from '../services/api';
import SkeletonLoader from '../components/common/SkeletonLoader';

const Analytics = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get('/analytics')
      .then((res) => {
        setData(res.data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, []);

  if (loading || !data) return <SkeletonLoader count={3} />;

  return (
    <Box display="flex" flexDirection="column" gap={3}>
      <Box>
        <Typography variant="h4" fontWeight={800}>
          Pharma Quality Analytics
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Longitudinal Trends, CAPA Resolution Rates, and Product Quality Intelligence
        </Typography>
      </Box>

      {/* Overview Metric Row */}
      <Grid container spacing={3}>
        <Grid item xs={12} sm={4}>
          <Paper sx={{ p: 3, borderRadius: 3, borderLeft: '4px solid #10b981' }}>
            <Typography variant="body2" color="text.secondary">CAPA Completion Rate</Typography>
            <Typography variant="h3" fontWeight={800} mt={1}>{data.capa_completion_rate}%</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={4}>
          <Paper sx={{ p: 3, borderRadius: 3, borderLeft: '4px solid #0284c7' }}>
            <Typography variant="body2" color="text.secondary">Avg Resolution Time</Typography>
            <Typography variant="h3" fontWeight={800} mt={1}>{data.avg_resolution_days} Days</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={4}>
          <Paper sx={{ p: 3, borderRadius: 3, borderLeft: '4px solid #8b5cf6' }}>
            <Typography variant="body2" color="text.secondary">Duplicate Complaint Rate</Typography>
            <Typography variant="h3" fontWeight={800} mt={1}>{data.duplicate_rate_percentage}%</Typography>
          </Paper>
        </Grid>
      </Grid>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3, borderRadius: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={2}>
              📈 Monthly Complaint Volume & High Risk Trend
            </Typography>
            <Box display="flex" flexDirection="column" gap={1.5}>
              {data.monthly_trends?.map((m) => (
                <Box key={m.month} display="flex" justifyContent="space-between" alignItems="center" p={1.5} borderRadius={2} sx={{ bgcolor: 'rgba(255,255,255,0.02)' }}>
                  <Typography variant="subtitle2" fontWeight={700}>{m.month}</Typography>
                  <Box display="flex" gap={1}>
                    <Chip label={`Total: ${m.complaints}`} size="small" variant="outlined" color="primary" />
                    <Chip label={`High Risk: ${m.high_risk}`} size="small" variant="outlined" color="error" />
                  </Box>
                </Box>
              ))}
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3, borderRadius: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={2}>
              💊 Top Products Flagged in Complaints
            </Typography>
            <Box display="flex" flexDirection="column" gap={1.5}>
              {data.top_products?.map((p, idx) => (
                <Box key={idx} display="flex" justifyContent="space-between" alignItems="center" p={1.5} borderRadius={2} sx={{ bgcolor: 'rgba(255,255,255,0.02)' }}>
                  <Typography variant="body2" fontWeight={600}>{p.product}</Typography>
                  <Chip label={`${p.count} Incidents`} size="small" color="secondary" />
                </Box>
              ))}
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Analytics;
