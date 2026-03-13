import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../services/api';

export const createInteraction = createAsyncThunk('interaction/create', async (data) => {
  const response = await api.post('/interactions', data);
  return response.data;
});

const interactionSlice = createSlice({
  name: 'interaction',
  initialState: { list: [], currentInteraction: null, enrichment: null, saving: false, error: null, successMessage: null },
  reducers: {
    clearMessages: (state) => { state.error = null; state.successMessage = null; }
  },
  extraReducers: (builder) => {
    builder
      .addCase(createInteraction.pending, (state) => { state.saving = true; state.error = null; })
      .addCase(createInteraction.fulfilled, (state, action) => { state.saving = false; state.currentInteraction = action.payload; state.successMessage = 'Interaction saved!'; })
      .addCase(createInteraction.rejected, (state, action) => { state.saving = false; state.error = action.error.message; });
  }
});

export const { clearMessages } = interactionSlice.actions;
export default interactionSlice.reducer;
