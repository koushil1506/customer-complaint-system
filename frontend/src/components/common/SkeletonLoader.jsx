import React from 'react';
import { Box, Skeleton, Card, CardContent } from '@mui/material';

const SkeletonLoader = ({ count = 3 }) => {
  return (
    <Box display="flex" flexDirection="column" gap={2}>
      {Array.from({ length: count }).map((_, index) => (
        <Card key={index} sx={{ borderRadius: 3 }}>
          <CardContent>
            <Skeleton variant="text" width="40%" height={30} />
            <Skeleton variant="rectangular" height={60} sx={{ my: 1, borderRadius: 2 }} />
            <Box display="flex" gap={2}>
              <Skeleton variant="rounded" width={80} height={24} />
              <Skeleton variant="rounded" width={80} height={24} />
            </Box>
          </CardContent>
        </Card>
      ))}
    </Box>
  );
};

export default SkeletonLoader;
