import React from 'react';
import { Chip } from '@mui/material';

const StatusChip = ({ status }) => {
  const getStyle = () => {
    switch (status) {
      case 'New':
        return { color: 'info', variant: 'outlined' };
      case 'Under Investigation':
        return { color: 'warning', variant: 'filled' };
      case 'CAPA Required':
        return { color: 'error', variant: 'filled' };
      case 'Closed':
        return { color: 'success', variant: 'filled' };
      case 'Rejected':
        return { color: 'default', variant: 'outlined' };
      default:
        return { color: 'default', variant: 'outlined' };
    }
  };

  const style = getStyle();

  return (
    <Chip
      label={status || 'New'}
      color={style.color}
      variant={style.variant}
      size="small"
      style={{ fontWeight: 600 }}
    />
  );
};

export default StatusChip;
