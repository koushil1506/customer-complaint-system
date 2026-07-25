import React, { useState } from 'react';
import { Drawer, Box, Typography, TextField, IconButton, Paper, List, ListItem, CircularProgress, Chip, Button } from '@mui/material';
import CloseIcon from '@mui/icons-material/Close';
import SendIcon from '@mui/icons-material/Send';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';
import api from '../../services/api';

const AIChatDrawer = ({ open, onClose, complaintId, trackingNumber }) => {
  const [messages, setMessages] = useState([
    {
      sender: 'assistant',
      text: `Hello! I am your AI Quality Assistant for complaint ${trackingNumber || ''}. How can I assist your investigation today?`,
    },
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [followups, setFollowups] = useState([
    'Why is this complaint High Risk?',
    'Suggest better CAPA recommendations.',
    'Are there any duplicate complaints logged?'
  ]);

  const handleSend = async (textToSend) => {
    const query = textToSend || input;
    if (!query.trim()) return;

    const newMessages = [...messages, { sender: 'user', text: query }];
    setMessages(newMessages);
    if (!textToSend) setInput('');
    setLoading(true);

    try {
      const response = await api.post('/chat', {
        complaint_id: complaintId,
        question: query,
      });

      setMessages([
        ...newMessages,
        { sender: 'assistant', text: response.data.answer },
      ]);
      if (response.data.suggested_followups?.length > 0) {
        setFollowups(response.data.suggested_followups);
      }
    } catch (err) {
      setMessages([
        ...newMessages,
        { sender: 'assistant', text: 'Apologies, I encountered an error querying complaint context.' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Drawer anchor="right" open={open} onClose={onClose} PaperProps={{ sx: { width: 440, p: 2.5 } }}>
      <Box display="flex" justifyContent="space-between" alignItems="center" pb={2} borderBottom="1px solid rgba(255,255,255,0.1)">
        <Box display="flex" alignItems="center" gap={1}>
          <AutoAwesomeIcon color="secondary" />
          <Typography variant="h6" fontWeight={700}>
            Ask AI Assistant
          </Typography>
        </Box>
        <IconButton onClick={onClose}>
          <CloseIcon />
        </IconButton>
      </Box>

      <Box sx={{ flexGrow: 1, overflowY: 'auto', my: 2, display: 'flex', flexDirection: 'column', gap: 1.5 }}>
        {messages.map((msg, i) => (
          <Paper
            key={i}
            elevation={0}
            sx={{
              p: 2,
              borderRadius: 3,
              alignSelf: msg.sender === 'user' ? 'flex-end' : 'flex-start',
              backgroundColor: msg.sender === 'user' ? 'primary.main' : 'rgba(255, 255, 255, 0.05)',
              color: msg.sender === 'user' ? '#fff' : 'text.primary',
              maxWidth: '88%',
            }}
          >
            <Typography variant="body2">{msg.text}</Typography>
          </Paper>
        ))}
        {loading && (
          <Box display="flex" alignItems="center" gap={1} p={1}>
            <CircularProgress size={16} />
            <Typography variant="caption" color="text.secondary">AI analyzing context...</Typography>
          </Box>
        )}
      </Box>

      {/* Suggested Followups */}
      {followups.length > 0 && (
        <Box mb={2} display="flex" flexDirection="column" gap={0.8}>
          <Typography variant="caption" color="text.secondary" fontWeight={700}>Suggested Questions:</Typography>
          {followups.map((f, idx) => (
            <Chip
              key={idx}
              label={f}
              onClick={() => handleSend(f)}
              size="small"
              variant="outlined"
              sx={{ cursor: 'pointer', justifyContent: 'flex-start' }}
            />
          ))}
        </Box>
      )}

      <Box display="flex" gap={1}>
        <TextField
          fullWidth
          size="small"
          placeholder="Ask a question about this complaint..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
        />
        <Button variant="contained" onClick={() => handleSend()} disabled={loading}>
          <SendIcon fontSize="small" />
        </Button>
      </Box>
    </Drawer>
  );
};

export default AIChatDrawer;
