import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';

const Dashboard = () => {
  const [stats, setStats] = useState({
    totalModules: 0,
    totalSOP: 0,
    recentQuestions: 0
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';
      const modules = await axios.get(`${apiUrl}/api/v1/modules/`);
      const sop = await axios.get(`${apiUrl}/api/v1/sop/`);
      
      setStats({
        totalModules: modules.data.length,
        totalSOP: sop.data.length,
        recentQuestions: 12
      });
    } catch (error) {
      console.error('Error fetching stats:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      {/* Hero Section */}
      <div className="bg-white rounded-lg shadow-lg p-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-4">Selamat Datang di AI Agent Assistant</h1>
        <p className="text-xl text-gray-600 mb-6">
          Sistem cerdas untuk membantu Anda memahami workflow, sistem operasional, dan SOP PT Mayora Indah Tbk
        </p>
        <div className="flex space-x-4">
          <Link to="/chat" className="bg-indigo-600 text-white px-6 py-3 rounded-lg hover:bg-indigo-700 transition">
            Mulai Chat dengan AI
          </Link>
          <Link to="/modules" className="bg-gray-200 text-gray-800 px-6 py-3 rounded-lg hover:bg-gray-300 transition">
            Lihat Modul Training
          </Link>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <div className="text-3xl font-bold text-indigo-600">{stats.totalModules}</div>
          <div className="text-gray-600 mt-2">Modul Training Tersedia</div>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <div className="text-3xl font-bold text-green-600">{stats.totalSOP}</div>
          <div className="text-gray-600 mt-2">SOP & Panduan Lengkap</div>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <div className="text-3xl font-bold text-orange-600">{stats.recentQuestions}</div>
          <div className="text-gray-600 mt-2">Pertanyaan yang Dijawab</div>
        </div>
      </div>

      {/* Features */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-xl font-bold text-gray-800 mb-4">📚 Fitur Utama</h3>
          <ul className="space-y-3 text-gray-700">
            <li>✓ Pemahaman Workflow Fisik Distribusi</li>
            <li>✓ Panduan Sistem Operasional</li>
            <li>✓ SOP & Do and Don'ts Lengkap</li>
            <li>✓ AI Assistant untuk Konsultasi Cepat</li>
          </ul>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-xl font-bold text-gray-800 mb-4">🎯 Tujuan Platform</h3>
          <ul className="space-y-3 text-gray-700">
            <li>✓ Memudahkan Onboarding Karyawan Baru</li>
            <li>✓ Standardisasi Pengetahuan Operasional</li>
            <li>✓ Mempercepat Pengambilan Keputusan</li>
            <li>✓ Meningkatkan Efisiensi Operasional</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
