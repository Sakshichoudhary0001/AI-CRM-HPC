import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../services/api';

export const fetchHCPs = createAsyncThunk('hcp/fetchAll', async (params = {}) => {
  const response = await api.get('/hcps', { params });
  return response.data;
});

export const searchHCPs = createAsyncThunk('hcp/search', async (searchTerm) => {
  const response = await api.get('/hcps', { params: { search: searchTerm } });
  return response.data;
});

const hcpSlice = createSlice({
  name: 'hcp',
  initialState: { list: [], selectedHCP: null, searchResults: [], loading: false, error: null },
  reducers: {
    selectHCP: (state, action) => { state.selectedHCP = action.payload; },
    clearSearchResults: (state) => { state.searchResults = []; }
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchHCPs.pending, (state) => { state.loading = true; })
      .addCase(fetchHCPs.fulfilled, (state, action) => { state.loading = false; state.list = action.payload; })
      .addCase(searchHCPs.fulfilled, (state, action) => { state.searchResults = action.payload; });
  }
});

export const { selectHCP, clearSearchResults } = hcpSlice.actions;
export default hcpSlice.reducer;
