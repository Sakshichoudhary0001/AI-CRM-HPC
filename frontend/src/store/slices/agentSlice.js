import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../services/api';

export const sendMessage = createAsyncThunk('agent/sendMessage', async ({ message, hcpId, sessionId }) => {
  const response = await api.post('/agent/chat', { message, hcp_id: hcpId, session_id: sessionId });
  return response.data;
});

export const extractFormData = createAsyncThunk('agent/extractFormData', async (text) => {
  const response = await api.post('/agent/process', { text, task: 'extract' });
  return response.data.result;
});

const agentSlice = createSlice({
  name: 'agent',
  initialState: { 
    messages: [], 
    sessionId: null, 
    suggestions: [], 
    loading: false, 
    extracting: false,
    extractedData: null,
    error: null 
  },
  reducers: {
    addUserMessage: (state, action) => { state.messages.push({ role: 'user', content: action.payload }); },
    clearChat: (state) => { state.messages = []; state.sessionId = null; state.suggestions = []; },
    clearExtractedData: (state) => { state.extractedData = null; }
  },
  extraReducers: (builder) => {
    builder
      .addCase(sendMessage.pending, (state) => { state.loading = true; })
      .addCase(sendMessage.fulfilled, (state, action) => {
        state.loading = false;
        state.sessionId = action.payload.session_id;
        state.messages.push({ role: 'assistant', content: action.payload.response });
        state.suggestions = action.payload.suggestions || [];
      })
      .addCase(sendMessage.rejected, (state) => {
        state.loading = false;
        state.messages.push({ role: 'assistant', content: 'Sorry, an error occurred.', isError: true });
      })
      .addCase(extractFormData.pending, (state) => { state.extracting = true; })
      .addCase(extractFormData.fulfilled, (state, action) => {
        state.extracting = false;
        state.extractedData = action.payload;
        state.messages.push({ role: 'assistant', content: '✓ Form fields populated from your description. Please review and save.' });
      })
      .addCase(extractFormData.rejected, (state) => {
        state.extracting = false;
        state.messages.push({ role: 'assistant', content: 'Sorry, could not extract form data.', isError: true });
      });
  }
});

export const { addUserMessage, clearChat, clearExtractedData } = agentSlice.actions;
export default agentSlice.reducer;
