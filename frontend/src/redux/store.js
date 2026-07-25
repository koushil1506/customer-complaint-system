import { configureStore } from '@reduxjs/toolkit';
import authReducer from './authSlice';
import complaintReducer from './complaintSlice';
import dashboardReducer from './dashboardSlice';
import analysisReducer from './analysisSlice';
import notificationReducer from './notificationSlice';
import themeReducer from './themeSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    complaints: complaintReducer,
    dashboard: dashboardReducer,
    analysis: analysisReducer,
    notifications: notificationReducer,
    theme: themeReducer,
  },
});
