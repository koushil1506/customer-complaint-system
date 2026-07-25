import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useDispatch, useSelector } from 'react-redux';
import {
  Box, Paper, Typography, Button, Tabs, Tab, Grid, Chip, Divider, Stack
} from '@mui/material';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';
import ArrowBackIcon from '@mui/icons-material/ArrowBack';
import DownloadIcon from '@mui/icons-material/Download';
import { fetchComplaintById } from '../redux/complaintSlice';
import RiskBadge from '../components/common/RiskBadge';
import StatusChip from '../components/common/StatusChip';
import ConfidenceBadge from '../components/common/ConfidenceBadge';
import ProcessingTimeline from '../components/common/ProcessingTimeline';
import CAPARecommendationCard from '../components/complaint/CAPARecommendationCard';
import InvestigationQuestionsCard from '../components/complaint/InvestigationQuestionsCard';
import AIChatDrawer from '../components/complaint/AIChatDrawer';
import SkeletonLoader from '../components/common/SkeletonLoader';

const ComplaintDetails = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const { currentComplaint: complaint, loading } = useSelector((state) => state.complaints);

  const [activeTab, setActiveTab] = useState(0);
  const [chatOpen, setChatOpen] = useState(false);

  useEffect(() => {
    dispatch(fetchComplaintById(id));
  }, [dispatch, id]);

  if (loading || !complaint) {
    return <SkeletonLoader count={4} />;
  }

  const ai = complaint.ai_analysis;

  return (
    <Box display="flex" flexDirection="column" gap={3}>
      <Box display="flex" justifyContent="space-between" alignItems="center" flexWrap="wrap" gap={2}>
        <Stack direction="row" spacing={1.5} alignItems="center">
          <Button startIcon={<ArrowBackIcon />} onClick={() => navigate('/complaints')}>
            Back
          </Button>
          <Box>
            <Typography variant="h4" fontWeight={800}>
              {complaint.tracking_number}
            </Typography>
            <Typography variant="body2" color="text.secondary">
              Product: {complaint.product_name} | Batch: {complaint.batch_number}
            </Typography>
          </Box>
        </Stack>

        <Stack direction="row" spacing={1.5} alignItems="center">
          <RiskBadge riskLevel={complaint.risk_level} />
          <StatusChip status={complaint.status} />
          <Button variant="outlined" startIcon={<DownloadIcon />} onClick={() => window.open(`/api/v1/export/pdf/${complaint.id}`, '_blank')}>
            PDF Report
          </Button>
          <Button
            variant="contained"
            color="secondary"
            startIcon={<AutoAwesomeIcon />}
            onClick={() => setChatOpen(true)}
          >
            Ask AI Assistant
          </Button>
        </Stack>
      </Box>

      {/* Tabs */}
      <Paper sx={{ borderRadius: 3 }}>
        <Tabs value={activeTab} onChange={(e, val) => setActiveTab(val)} sx={{ px: 2 }}>
          <Tab label="Overview" />
          <Tab label="AI Analysis & Reasoning" />
          <Tab label="Root Cause & CAPA" />
          <Tab label="Investigation Checklist" />
          <Tab label="Timeline & History" />
        </Tabs>
      </Paper>

      {/* Tab 0: Overview */}
      {activeTab === 0 && (
        <Grid container spacing={3}>
          <Grid item xs={12} md={8}>
            <Paper sx={{ p: 3, borderRadius: 3 }}>
              <Typography variant="h6" fontWeight={700} gutterBottom>
                Raw Complaint Statement
              </Typography>
              <Typography variant="body1" sx={{ whiteSpace: 'pre-wrap', lineHeight: 1.7 }}>
                {complaint.raw_text}
              </Typography>
            </Paper>
          </Grid>
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 3, borderRadius: 3 }}>
              <Typography variant="h6" fontWeight={700} mb={2}>
                Reporter & Meta Info
              </Typography>
              <Box display="flex" flexDirection="column" gap={1.5}>
                <Typography variant="body2"><strong>Reporter Type:</strong> {complaint.reporter_type}</Typography>
                <Typography variant="body2"><strong>Complainant:</strong> {complaint.complainant_name || 'N/A'}</Typography>
                <Typography variant="body2"><strong>Contact:</strong> {complaint.complainant_contact || 'N/A'}</Typography>
                <Typography variant="body2"><strong>Category:</strong> {complaint.category}</Typography>
                <Typography variant="body2"><strong>Logged At:</strong> {new Date(complaint.created_at).toLocaleString()}</Typography>
              </Box>
            </Paper>
          </Grid>
        </Grid>
      )}

      {/* Tab 1: AI Analysis */}
      {activeTab === 1 && (
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Paper sx={{ p: 3, borderRadius: 3 }}>
              <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                <Typography variant="h6" fontWeight={700}>
                  🤖 Executive AI Complaint Summary
                </Typography>
                {ai && <ConfidenceBadge score={ai.confidence_score} />}
              </Box>
              <Typography variant="body1" paragraph fontWeight={500}>
                {ai?.summary || 'AI Analysis unavailable.'}
              </Typography>

              <Divider sx={{ my: 2 }} />

              <Typography variant="subtitle1" fontWeight={700} color="primary" gutterBottom>
                AI Explainability & Reasoning Matrix
              </Typography>
              <Typography variant="body2" color="text.secondary" paragraph>
                {ai?.reasoning || 'No specific reasoning recorded.'}
              </Typography>

              {ai?.is_duplicate && (
                <Paper sx={{ p: 2, bgcolor: 'rgba(239, 68, 68, 0.1)', border: '1px solid rgba(239, 68, 68, 0.3)', borderRadius: 2, mt: 2 }}>
                  <Typography variant="subtitle2" color="error" fontWeight={700}>
                    ⚠️ Potential Duplicate Flagged (Similarity: {Math.round((ai.similarity_score || 0) * 100)}%)
                  </Typography>
                  <Typography variant="caption">Matches historical complaint ID #{ai.duplicate_of_id}</Typography>
                </Paper>
              )}
            </Paper>
          </Grid>
        </Grid>
      )}

      {/* Tab 2: Root Cause & CAPA */}
      {activeTab === 2 && (
        <Grid container spacing={3}>
          <Grid item xs={12} md={6}>
            <Paper sx={{ p: 3, borderRadius: 3 }}>
              <Typography variant="h6" fontWeight={700} mb={2}>
                🐟 Ishikawa 6M Root Cause Analysis
              </Typography>
              <Box display="flex" flexDirection="column" gap={2}>
                {ai?.root_causes?.map((rc, idx) => (
                  <Box key={idx} p={2} borderRadius={2} sx={{ bgcolor: 'rgba(255, 255, 255, 0.03)', border: '1px solid rgba(255, 255, 255, 0.08)' }}>
                    <Chip label={`Factor: ${rc.factor}`} size="small" color="secondary" sx={{ mb: 1 }} />
                    <Typography variant="body2" fontWeight={600}>{rc.cause}</Typography>
                  </Box>
                ))}
              </Box>
            </Paper>
          </Grid>
          <Grid item xs={12} md={6}>
            <Typography variant="h6" fontWeight={700} mb={2}>
              🛡️ Corrective & Preventive Actions (CAPA)
            </Typography>
            <CAPARecommendationCard capas={ai?.capa_recommendations} />
          </Grid>
        </Grid>
      )}

      {/* Tab 3: Investigation Checklist */}
      {activeTab === 3 && (
        <InvestigationQuestionsCard questions={ai?.investigation_questions} />
      )}

      {/* Tab 4: Timeline & History */}
      {activeTab === 4 && (
        <Box display="flex" flexDirection="column" gap={3}>
          <ProcessingTimeline timeline={ai?.processing_timeline} />
        </Box>
      )}

      {/* Ask AI Chat Drawer */}
      <AIChatDrawer
        open={chatOpen}
        onClose={() => setChatOpen(false)}
        complaintId={complaint.id}
        trackingNumber={complaint.tracking_number}
      />
    </Box>
  );
};

export default ComplaintDetails;
