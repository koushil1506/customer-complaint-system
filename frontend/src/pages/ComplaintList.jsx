import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import {
  Box, Paper, Typography, TextField, Button, Table, TableBody, TableCell,
  TableContainer, TableHead, TableRow, TablePagination, Tabs, Tab, Stack
} from '@mui/material';
import DownloadIcon from '@mui/icons-material/Download';
import SearchIcon from '@mui/icons-material/Search';
import AddIcon from '@mui/icons-material/Add';
import { fetchComplaints } from '../redux/complaintSlice';
import RiskBadge from '../components/common/RiskBadge';
import StatusChip from '../components/common/StatusChip';
import SkeletonLoader from '../components/common/SkeletonLoader';
import api from '../services/api';

const ComplaintList = () => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { items, total, loading } = useSelector((state) => state.complaints);

  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(10);
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('ALL');

  useEffect(() => {
    dispatch(fetchComplaints({
      page: page + 1,
      size: rowsPerPage,
      search: search || undefined,
      status: statusFilter === 'ALL' ? undefined : statusFilter
    }));
  }, [dispatch, page, rowsPerPage, search, statusFilter]);

  const handleExportCSV = () => {
    window.open('/api/v1/export/csv', '_blank');
  };

  return (
    <Box display="flex" flexDirection="column" gap={3}>
      <Box display="flex" justifyContent="space-between" alignItems="center">
        <Box>
          <Typography variant="h4" fontWeight={800}>
            Complaint Records
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Enterprise Complaint Master Registry & AI Analysis Search
          </Typography>
        </Box>
        <Stack direction="row" spacing={1.5}>
          <Button variant="outlined" startIcon={<DownloadIcon />} onClick={handleExportCSV}>
            Export CSV
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={() => navigate('/upload')}>
            New Complaint
          </Button>
        </Stack>
      </Box>

      {/* Filter Tabs & Search */}
      <Paper sx={{ p: 2, borderRadius: 3 }}>
        <Box display="flex" justifyContent="space-between" alignItems="center" flexWrap="wrap" gap={2}>
          <Tabs value={statusFilter} onChange={(e, val) => setStatusFilter(val)}>
            <Tab label="All Statuses" value="ALL" />
            <Tab label="New" value="New" />
            <Tab label="Under Investigation" value="Under Investigation" />
            <Tab label="CAPA Required" value="CAPA Required" />
            <Tab label="Closed" value="Closed" />
          </Tabs>

          <TextField
            size="small"
            placeholder="Search tracking#, product, batch..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            InputProps={{
              startAdornment: <SearchIcon fontSize="small" sx={{ mr: 1, color: 'text.secondary' }} />,
            }}
            sx={{ width: 280 }}
          />
        </Box>
      </Paper>

      {/* Table */}
      <Paper sx={{ borderRadius: 3, overflow: 'hidden' }}>
        {loading ? (
          <Box p={3}><SkeletonLoader count={3} /></Box>
        ) : (
          <TableContainer>
            <Table>
              <TableHead sx={{ backgroundColor: 'rgba(255, 255, 255, 0.02)' }}>
                <TableRow>
                  <TableCell fontWeight={700}>Tracking #</TableCell>
                  <TableCell fontWeight={700}>Product Name</TableCell>
                  <TableCell fontWeight={700}>Batch #</TableCell>
                  <TableCell fontWeight={700}>Category</TableCell>
                  <TableCell fontWeight={700}>Risk Level</TableCell>
                  <TableCell fontWeight={700}>Status</TableCell>
                  <TableCell fontWeight={700}>Logged Date</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {items.map((row) => (
                  <TableRow
                    key={row.id}
                    hover
                    sx={{ cursor: 'pointer' }}
                    onClick={() => navigate(`/complaints/${row.id}`)}
                  >
                    <TableCell fontWeight={700} color="primary.main">{row.tracking_number}</TableCell>
                    <TableCell>{row.product_name}</TableCell>
                    <TableCell>{row.batch_number}</TableCell>
                    <TableCell>{row.category}</TableCell>
                    <TableCell><RiskBadge riskLevel={row.risk_level} /></TableCell>
                    <TableCell><StatusChip status={row.status} /></TableCell>
                    <TableCell>{new Date(row.created_at).toLocaleDateString()}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        )}
        <TablePagination
          rowsPerPageOptions={[5, 10, 25]}
          component="div"
          count={total}
          rowsPerPage={rowsPerPage}
          page={page}
          onPageChange={(e, newPage) => setPage(newPage)}
          onRowsPerPageChange={(e) => { setRowsPerPage(parseInt(e.target.value, 10)); setPage(0); }}
        />
      </Paper>
    </Box>
  );
};

export default ComplaintList;
