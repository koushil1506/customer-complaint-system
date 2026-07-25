import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import { Grid, Paper, Typography, Box, Button, Chip } from '@mui/material';
import AssignmentIcon from '@mui/icons-material/Assignment';
import WarningIcon from '@mui/icons-material/Warning';
import CheckCircleIcon from '@mui/icons-material/CheckCircle';
import ErrorIcon from '@mui/icons-material/Error';
import AddIcon from '@mui/icons-material/Add';
import { fetchDashboardMetrics } from '../redux/dashboardSlice';
import RiskBadge from '../components/common/RiskBadge';
import StatusChip from '../components/common/StatusChip';
import SkeletonLoader from '../components/common/SkeletonLoader';

const Dashboard = () => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { metrics, loading } = useSelector((state) => state.dashboard);

  useEffect(() => {
    dispatch(fetchDashboardMetrics());
  }, [dispatch]);

  if (loading || !metrics) {
    return <SkeletonLoader count={4} />;
  }

  const statCards = [
    { title: 'Total Logged', value: metrics.total_complaints, icon: <AssignmentIcon color="primary" />, color: '#0284c7' },
    { title: 'Open Complaints', value: metrics.open_complaints, icon: <WarningIcon color="warning" />, color: '#f59e0b' },
    { title: 'Closed / Resolved', value: metrics.closed_complaints, icon: <CheckCircleIcon color="success" />, color: '#10b981' },
    { title: 'Critical Severity', value: metrics.critical_complaints, icon: <ErrorIcon color="error" />, color: '#ef4444' },
  ];

  return (
    <Box display="flex" flexDirection="column" gap={3}>
      <Box display="flex" justifyContent="space-between" alignItems="center">
        <Box>
          <Typography variant="h4" fontWeight={800} color="text.primary">
            Quality Assurance Dashboard
          </Typography>
          <Typography variant="body2" color="text.secondary">
            AI Automated Customer Complaint Processing & Risk Intelligence
          </Typography>
        </Box>
        <Button variant="contained" startIcon={<AddIcon />} onClick={() => navigate('/upload')}>
          Log New Complaint
        </Button>
      </Box>

      {/* Metric Cards */}
      <Grid container spacing={2.5}>
        {statCards.map((stat, i) => (
          <Grid item xs={12} sm={6} md={3} key={i}>
            <Paper sx={{ p: 2.5, borderRadius: 3, borderLeft: `4px solid ${stat.color}` }}>
              <Box display="flex" justifyContent="space-between" alignItems="center">
                <Typography variant="body2" color="text.secondary" fontWeight={600}>
                  {stat.title}
                </Typography>
                {stat.icon}
              </Box>
              <Typography variant="h3" fontWeight={800} mt={1}>
                {stat.value}
              </Typography>
            </Paper>
          </Grid>
        ))}
      </Grid>

      {/* Category Breakdown & Recent Complaints */}
      <Grid container spacing={3}>
        <Grid item xs={12} md={7}>
          <Paper sx={{ p: 3, borderRadius: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={2}>
              📋 Recent AI Analyzed Complaints
            </Typography>
            <Box display="flex" flexDirection="column" gap={1.5}>
              {metrics.recent_complaints?.map((comp) => (
                <Paper
                  key={comp.id}
                  variant="outlined"
                  sx={{
                    p: 2,
                    borderRadius: 2,
                    cursor: 'pointer',
                    '&:hover': { backgroundColor: 'rgba(255, 255, 255, 0.03)' },
                  }}
                  onClick={() => navigate(`/complaints/${comp.id}`)}
                >
                  <Box display="flex" justifyContent="space-between" alignItems="center">
                    <Box>
                      <Typography variant="subtitle2" fontWeight={700}>
                        {comp.tracking_number} — {comp.product_name}
                      </Typography>
                      <Typography variant="caption" color="text.secondary">
                        Logged: {new Date(comp.created_at).toLocaleDateString()}
                      </Typography>
                    </Box>
                    <Box display="flex" gap={1} alignItems="center">
                      <RiskBadge riskLevel={comp.risk_level} />
                      <StatusChip status={comp.status} />
                    </Box>
                  </Box>
                </Paper>
              ))}
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} md={5}>
          <Paper sx={{ p: 3, borderRadius: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={2}>
              📊 Category Distribution
            </Typography>
            <Box display="flex" flexDirection="column" gap={1.5}>
              {Object.entries(metrics.categories || {}).map(([cat, count]) => (
                <Box key={cat} display="flex" justifyContent="space-between" alignItems="center" p={1} borderRadius={2} sx={{ bgcolor: 'rgba(255, 255, 255, 0.02)' }}>
                  <Typography variant="body2" fontWeight={600}>{cat}</Typography>
                  <Chip label={`${count} Complaints`} size="small" variant="outlined" color="primary" />
                </Box>
              ))}
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;
