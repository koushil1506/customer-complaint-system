import React from 'react';
import { Paper, Typography, List, ListItem, ListItemIcon, ListItemText } from '@mui/material';
import HelpOutlineIcon from '@mui/icons-material/HelpOutline';

const InvestigationQuestionsCard = ({ questions = [] }) => {
  return (
    <Paper sx={{ p: 3, borderRadius: 3 }}>
      <Typography variant="h6" fontWeight={700} gutterBottom>
        🔍 Site Investigation Checklist Questions
      </Typography>
      <List>
        {questions.map((q, idx) => (
          <ListItem key={idx} sx={{ px: 0, py: 1 }}>
            <ListItemIcon sx={{ minWidth: 36 }}>
              <HelpOutlineIcon color="secondary" fontSize="small" />
            </ListItemIcon>
            <ListItemText
              primary={q}
              primaryTypographyProps={{ variant: 'body2', fontWeight: 500 }}
            />
          </ListItem>
        ))}
      </List>
    </Paper>
  );
};

export default InvestigationQuestionsCard;
