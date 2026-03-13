import React, { useEffect } from 'react';
import { useDispatch } from 'react-redux';
import { fetchHCPs } from '../store/slices/hcpSlice';
import StructuredForm from '../components/StructuredForm';
import ChatInterface from '../components/ChatInterface';
import './LogInteractionScreen.css';

const LogInteractionScreen = () => {
  const dispatch = useDispatch();

  useEffect(() => { dispatch(fetchHCPs()); }, [dispatch]);

  return (
    <div className="log-interaction-screen">
      <h1 className="page-title">Log HCP Interaction</h1>
      <div className="interaction-layout">
        <div className="form-panel">
          <StructuredForm />
        </div>
        <div className="chat-panel">
          <ChatInterface />
        </div>
      </div>
    </div>
  );
};
export default LogInteractionScreen;
