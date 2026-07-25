import React from 'react';
import { Chip } from '@mui/material';

const RiskBadge = ({ riskLevel }) => {
  const getColors = () => {
    switch (riskLevel) {
      case 'High':
        return { bg: '#fee2e2', color: '#dc2626', border: '#fca5a5' };
      case 'Medium':
        return { bg: '#fef3c7', color: '#d97706', border: '#fcd34d' };
      case 'Low':
        return { bg: '#dcfce7', color: '#16a34a', border: '#86efac' };
      default:
        return { bg: '#f3f4f6', color: '#4b5563', border: '#d1d5db' };
    }
  };

  const colors = getColors();

  return (
    <Chip
      label={`Risk: ${riskLevel || 'Unknown'}`}
      size="small"
      style={{
        backgroundColor: colors.bg,
        color: colors.color,
        border: `1px solid ${colors.border}`,
        fontWeight: 700,
        fontSize: '0.75rem',
      }}
    />
  );
};

export default RiskBadge;
