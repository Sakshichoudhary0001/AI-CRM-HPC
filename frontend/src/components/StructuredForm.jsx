import React, { useState, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { createInteraction } from '../store/slices/interactionSlice';
import { selectHCP, clearSearchResults } from '../store/slices/hcpSlice';
import { clearExtractedData } from '../store/slices/agentSlice';
import './StructuredForm.css';

const StructuredForm = () => {
  const dispatch = useDispatch();
  const { list: hcpList, selectedHCP } = useSelector(state => state.hcp);
  const { saving } = useSelector(state => state.interaction);
  const { extractedData } = useSelector(state => state.agent);
  const [hcpSearch, setHcpSearch] = useState('');
  const [showHcpDropdown, setShowHcpDropdown] = useState(false);
  const [form, setForm] = useState({
    interaction_type: 'meeting',
    interaction_date: new Date().toISOString().split('T')[0],
    interaction_time: new Date().toTimeString().slice(0, 5),
    attendees: '',
    topics_discussed: '',
    materials_shared: [],
    samples_distributed: [],
    sentiment: 'neutral',
    outcomes: '',
    followup_actions: ''
  });
  const [aiSuggestions] = useState([
    'Schedule follow-up meeting in 2 weeks',
    'Send OncoBoost Phase III PDF',
    'Add Dr. Sharma to advisory board invite list'
  ]);

  // Apply extracted data from AI chat
  useEffect(() => {
    if (extractedData) {
      setForm(prev => ({
        ...prev,
        interaction_type: extractedData.interaction_type || prev.interaction_type,
        interaction_date: extractedData.date || prev.interaction_date,
        interaction_time: extractedData.time || prev.interaction_time,
        attendees: extractedData.attendees || prev.attendees,
        topics_discussed: extractedData.topics_discussed || prev.topics_discussed,
        sentiment: extractedData.sentiment || prev.sentiment,
        outcomes: extractedData.outcomes || prev.outcomes,
        followup_actions: extractedData.followup_actions || prev.followup_actions
      }));
      // Set HCP search field if name was extracted
      if (extractedData.hcp_name) {
        const extractedName = extractedData.hcp_name.toLowerCase().replace(/^dr\.?\s*/i, '');
        setHcpSearch(extractedData.hcp_name);
        // Try to find matching HCP in list (match on first name, last name, or full name)
        const matchedHCP = hcpList.find(hcp => {
          const firstName = hcp.first_name.toLowerCase();
          const lastName = hcp.last_name.toLowerCase();
          const fullName = `${firstName} ${lastName}`;
          return fullName.includes(extractedName) || 
                 lastName.includes(extractedName) || 
                 extractedName.includes(lastName) ||
                 extractedName.includes(firstName);
        });
        if (matchedHCP) {
          dispatch(selectHCP(matchedHCP));
          setHcpSearch(`${matchedHCP.first_name} ${matchedHCP.last_name}`);
        }
      }
      dispatch(clearExtractedData());
    }
  }, [extractedData, dispatch, hcpList]);

  const filteredHCPs = hcpList.filter(hcp => 
    `${hcp.first_name} ${hcp.last_name}`.toLowerCase().includes(hcpSearch.toLowerCase())
  );

  const handleHCPSelect = (hcp) => {
    dispatch(selectHCP(hcp));
    setHcpSearch(`${hcp.first_name} ${hcp.last_name}`);
    setShowHcpDropdown(false);
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm(prev => ({ ...prev, [name]: value }));
  };

  const handleSentimentChange = (sentiment) => {
    setForm(prev => ({ ...prev, sentiment }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    // If no HCP selected but search has value, try to find a match
    let hcpToUse = selectedHCP;
    if (!hcpToUse && hcpSearch.trim()) {
      const searchName = hcpSearch.toLowerCase().replace(/^dr\\.?\\s*/i, '');
      hcpToUse = hcpList.find(hcp => {
        const firstName = hcp.first_name.toLowerCase();
        const lastName = hcp.last_name.toLowerCase();
        const fullName = `${firstName} ${lastName}`;
        return fullName.includes(searchName) || lastName.includes(searchName) || searchName.includes(lastName);
      });
      if (hcpToUse) {
        dispatch(selectHCP(hcpToUse));
      }
    }
    
    if (!hcpToUse) { 
      alert('Please select an HCP from the dropdown'); 
      return; 
    }
    
    const payload = {
      hcp_id: hcpToUse.id,
      interaction_type: form.interaction_type,
      interaction_date: `${form.interaction_date}T${form.interaction_time}:00`,
      raw_notes: form.topics_discussed,
      location: form.attendees,
      samples_provided: form.samples_distributed,
      materials_shared: form.materials_shared
    };
    await dispatch(createInteraction(payload));
  };

  return (
    <form className="structured-form" onSubmit={handleSubmit}>
      <div className="form-section">
        <h3 className="section-title">Interaction Details</h3>
        
        <div className="form-row">
          <div className="form-group flex-1">
            <label>HCP Name</label>
            <div className="hcp-search-wrapper">
              <input
                type="text"
                placeholder="Search or select HCP..."
                value={hcpSearch}
                onChange={(e) => { setHcpSearch(e.target.value); setShowHcpDropdown(true); }}
                onFocus={() => setShowHcpDropdown(true)}
              />
              {showHcpDropdown && filteredHCPs.length > 0 && (
                <ul className="hcp-dropdown">
                  {filteredHCPs.slice(0, 5).map(hcp => (
                    <li key={hcp.id} onClick={() => handleHCPSelect(hcp)}>
                      {hcp.first_name} {hcp.last_name} - {hcp.specialty}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </div>
          <div className="form-group flex-1">
            <label>Interaction Type</label>
            <select name="interaction_type" value={form.interaction_type} onChange={handleChange}>
              <option value="meeting">Meeting</option>
              <option value="phone_call">Phone Call</option>
              <option value="video_call">Video Call</option>
              <option value="email">Email</option>
              <option value="conference">Conference</option>
            </select>
          </div>
        </div>

        <div className="form-row">
          <div className="form-group flex-1">
            <label>Date</label>
            <input type="date" name="interaction_date" value={form.interaction_date} onChange={handleChange} />
          </div>
          <div className="form-group flex-1">
            <label>Time</label>
            <input type="time" name="interaction_time" value={form.interaction_time} onChange={handleChange} />
          </div>
        </div>

        <div className="form-group">
          <label>Attendees</label>
          <input type="text" name="attendees" value={form.attendees} onChange={handleChange} placeholder="Enter names or search..." />
        </div>

        <div className="form-group">
          <label>Topics Discussed</label>
          <textarea name="topics_discussed" value={form.topics_discussed} onChange={handleChange} rows="3" placeholder="Enter key discussion points..." />
        </div>

        <button type="button" className="voice-note-btn">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/>
            <path d="M19 10v2a7 7 0 0 1-14 0v-2"/>
            <line x1="12" y1="19" x2="12" y2="23"/><line x1="8" y1="23" x2="16" y2="23"/>
          </svg>
          Summarize from Voice Note (Requires Consent)
        </button>
      </div>

      <div className="form-section">
        <h3 className="section-title">Materials Shared / Samples Distributed</h3>
        
        <div className="materials-section">
          <div className="materials-row">
            <span className="materials-label">Materials Shared</span>
            <button type="button" className="add-btn">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/>
              </svg>
              Search/Add
            </button>
          </div>
          <p className="no-items">No materials added.</p>
        </div>

        <div className="materials-section">
          <div className="materials-row">
            <span className="materials-label">Samples Distributed</span>
            <button type="button" className="add-btn">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
              Add Sample
            </button>
          </div>
          <p className="no-items">No samples added.</p>
        </div>
      </div>

      <div className="form-section">
        <h3 className="section-title">Observed/Inferred HCP Sentiment</h3>
        <div className="sentiment-options">
          <label className={`sentiment-option ${form.sentiment === 'positive' ? 'selected' : ''}`}>
            <input type="radio" name="sentiment" checked={form.sentiment === 'positive'} onChange={() => handleSentimentChange('positive')} />
            <span className="sentiment-icon positive">😊</span>
            <span>Positive</span>
          </label>
          <label className={`sentiment-option ${form.sentiment === 'neutral' ? 'selected' : ''}`}>
            <input type="radio" name="sentiment" checked={form.sentiment === 'neutral'} onChange={() => handleSentimentChange('neutral')} />
            <span className="sentiment-icon neutral">😐</span>
            <span>Neutral</span>
          </label>
          <label className={`sentiment-option ${form.sentiment === 'negative' ? 'selected' : ''}`}>
            <input type="radio" name="sentiment" checked={form.sentiment === 'negative'} onChange={() => handleSentimentChange('negative')} />
            <span className="sentiment-icon negative">😞</span>
            <span>Negative</span>
          </label>
        </div>
      </div>

      <div className="form-section">
        <div className="form-group">
          <label>Outcomes</label>
          <textarea name="outcomes" value={form.outcomes} onChange={handleChange} rows="2" placeholder="Key outcomes or agreements..." />
        </div>

        <div className="form-group">
          <label>Follow-up Actions</label>
          <textarea name="followup_actions" value={form.followup_actions} onChange={handleChange} rows="2" placeholder="Enter next steps or tasks..." />
        </div>
      </div>

      <div className="form-section ai-suggestions">
        <h3 className="section-title">AI Suggested Follow-ups:</h3>
        <ul className="suggestions-list">
          {aiSuggestions.map((suggestion, idx) => (
            <li key={idx} className="suggestion-item">
              <span className="bullet">•</span>
              <a href="#" onClick={(e) => e.preventDefault()}>{suggestion}</a>
            </li>
          ))}
        </ul>
      </div>

      <button type="submit" className="submit-btn" disabled={saving || (!selectedHCP && !hcpSearch.trim())}>
        {saving ? 'Saving...' : 'Save Interaction'}
      </button>
    </form>
  );
};

export default StructuredForm;
