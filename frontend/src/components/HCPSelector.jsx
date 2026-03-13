import React, { useState, useRef, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { searchHCPs, selectHCP, clearSearchResults } from '../store/slices/hcpSlice';
import './HCPSelector.css';

const HCPSelector = () => {
  const dispatch = useDispatch();
  const [query, setQuery] = useState('');
  const [isOpen, setIsOpen] = useState(false);
  const { searchResults, selectedHCP, loading } = useSelector(state => state.hcp);
  const wrapperRef = useRef(null);

  useEffect(() => {
    const handleClickOutside = (e) => {
      if (wrapperRef.current && !wrapperRef.current.contains(e.target)) {
        setIsOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  useEffect(() => {
    const timer = setTimeout(() => {
      if (query.trim().length >= 2) {
        dispatch(searchHCPs(query.trim()));
        setIsOpen(true);
      } else {
        dispatch(clearSearchResults());
        setIsOpen(false);
      }
    }, 300);
    return () => clearTimeout(timer);
  }, [query, dispatch]);

  const handleSelect = (hcp) => {
    dispatch(selectHCP(hcp));
    setQuery(`${hcp.first_name} ${hcp.last_name}`);
    setIsOpen(false);
    dispatch(clearSearchResults());
  };

  return (
    <div className="hcp-selector" ref={wrapperRef}>
      <label className="input-label">Healthcare Professional</label>
      <div className="search-wrapper">
        <input
          type="text"
          className="search-input"
          placeholder="Search by name, specialty, or institution..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onFocus={() => searchResults.length > 0 && setIsOpen(true)}
        />
        {loading && <span className="search-spinner" />}
        {selectedHCP && <span className="selected-badge">Selected</span>}
      </div>
      {isOpen && searchResults.length > 0 && (
        <ul className="search-dropdown">
          {searchResults.map(hcp => (
            <li key={hcp.id} className="dropdown-item" onClick={() => handleSelect(hcp)}>
              <div className="hcp-info">
                <span className="hcp-name">{hcp.first_name} {hcp.last_name}, {hcp.credentials}</span>
                <span className="hcp-specialty">{hcp.specialty} - {hcp.institution}</span>
              </div>
            </li>
          ))}
        </ul>
      )}
      {isOpen && query.length >= 2 && searchResults.length === 0 && !loading && (
        <div className="no-results">No HCPs found matching "{query}"</div>
      )}
    </div>
  );
};

export default HCPSelector;
