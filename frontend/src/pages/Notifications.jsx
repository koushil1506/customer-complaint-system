import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { Box, Paper, Typography, Button, List, ListItem, ListItemIcon, ListItemText, Chip } from '@mui/material';
import NotificationsIcon from '@mui/icons-material/Notifications';
import DoneAllIcon from '@mui/icons-material/DoneAll';
import { fetchNotifications } from '../redux/notificationSlice';
import api from '../services/api';

const Notifications = () => {
  const dispatch = useDispatch();
  const { items } = useSelector((state) => state.notifications);

  useEffect(() => {
    dispatch(fetchNotifications());
  }, [dispatch]);

  const handleMarkAllRead = async () => {
    await api.put('/notifications/read-all');
    dispatch(fetchNotifications());
  };

  return (
    <Box display="flex" flexDirection="column" gap={3}>
      <Box display="flex" justifyContent="space-between" alignItems="center">
        <Box>
          <Typography variant="h4" fontWeight={800}>
            Notifications Center
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Real-time System & AI Workflow Alerts
          </Typography>
        </Box>
        <Button startIcon={<DoneAllIcon />} onClick={handleMarkAllRead}>
          Mark All as Read
        </Button>
      </Box>

      <Paper sx={{ p: 2, borderRadius: 3 }}>
        <List>
          {items.map((n) => (
            <ListItem key={n.id} sx={{ borderBottom: '1px solid rgba(255,255,255,0.05)', py: 1.5 }}>
              <ListItemIcon sx={{ minWidth: 40 }}>
                <NotificationsIcon color={n.type === 'alert' ? 'error' : 'primary'} />
              </ListItemIcon>
              <ListItemText
                primary={n.title}
                secondary={`${n.message} — ${new Date(n.created_at).toLocaleString()}`}
                primaryTypographyProps={{ fontWeight: n.is_read ? 500 : 700 }}
              />
              {!n.is_read && <Chip label="New" size="small" color="error" />}
            </ListItem>
          ))}
        </List>
      </Paper>
    </Box>
  );
};

export default Notifications;
