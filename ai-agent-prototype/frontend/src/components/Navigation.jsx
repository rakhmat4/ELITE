import React from 'react';
import { Link } from 'react-router-dom';

const Navigation = () => {
  return (
    <nav className="bg-indigo-600 text-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center space-x-2">
            <span className="text-2xl font-bold">🤖</span>
            <Link to="/" className="text-xl font-bold hover:text-indigo-100">
              PT Mayora AI Agent
            </Link>
          </div>
          <div className="flex space-x-6">
            <Link to="/" className="hover:text-indigo-200 transition">Dashboard</Link>
            <Link to="/chat" className="hover:text-indigo-200 transition">Chat Assistant</Link>
            <Link to="/modules" className="hover:text-indigo-200 transition">Modul Training</Link>
            <Link to="/sop" className="hover:text-indigo-200 transition">SOP & Panduan</Link>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navigation;
