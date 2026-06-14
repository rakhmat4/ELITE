import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navigation from './components/Navigation';
import Dashboard from './pages/Dashboard';
import ChatAssistant from './pages/ChatAssistant';
import ModuleLibrary from './pages/ModuleLibrary';
import SOPGuide from './pages/SOPGuide';
import './App.css';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
        <Navigation />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/chat" element={<ChatAssistant />} />
            <Route path="/modules" element={<ModuleLibrary />} />
            <Route path="/sop" element={<SOPGuide />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
