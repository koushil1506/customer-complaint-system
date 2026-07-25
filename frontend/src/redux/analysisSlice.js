import { createSlice } from '@reduxjs/toolkit';

const analysisSlice = createSlice({
  name: 'analysis',
  initialState: {
    model: 'gemma2-9b-it',
    availableModels: ['gemma2-9b-it', 'llama-3.3-70b-versatile'],
  },
  reducers: {
    setSelectedModel: (state, action) => {
      state.model = action.payload;
    },
  },
});

export const { setSelectedModel } = analysisSlice.actions;
export default analysisSlice.reducer;
