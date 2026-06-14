import React, { useState, useEffect } from 'react';
import axios from 'axios';

const ModuleLibrary = () => {
  const [modules, setModules] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedCategory, setSelectedCategory] = useState('all');
  const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  useEffect(() => {
    fetchModules();
  }, [selectedCategory]);

  const fetchModules = async () => {
    try {
      setLoading(true);
      const url = selectedCategory === 'all'
        ? `${apiUrl}/api/v1/modules/`
        : `${apiUrl}/api/v1/modules/?category=${selectedCategory}`;
      const response = await axios.get(url);
      setModules(response.data);
    } catch (error) {
      console.error('Error fetching modules:', error);
    } finally {
      setLoading(false);
    }
  };

  const categories = [
    { value: 'all', label: 'Semua Modul' },
    { value: 'workflow', label: 'Workflow' },
    { value: 'sistem', label: 'Sistem' },
    { value: 'sop', label: 'SOP' }
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white rounded-lg shadow p-6">
        <h1 className="text-3xl font-bold text-gray-800 mb-2">📚 Perpustakaan Modul Training</h1>
        <p className="text-gray-600">Akses semua modul training untuk memahami operasional PT Mayora</p>
      </div>

      {/* Filter */}
      <div className="bg-white rounded-lg shadow p-4">
        <h3 className="text-lg font-semibold mb-4">Filter Kategori</h3>
        <div className="flex flex-wrap gap-2">
          {categories.map(cat => (
            <button
              key={cat.value}
              onClick={() => setSelectedCategory(cat.value)}
              className={`px-4 py-2 rounded-lg transition ${
                selectedCategory === cat.value
                  ? 'bg-indigo-600 text-white'
                  : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
              }`}
            >
              {cat.label}
            </button>
          ))}
        </div>
      </div>

      {/* Modules Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {loading ? (
          <div className="col-span-full text-center py-8">Loading...</div>
        ) : modules.length === 0 ? (
          <div className="col-span-full text-center py-8 text-gray-500">Tidak ada modul ditemukan</div>
        ) : (
          modules.map(module => (
            <div key={module.id} className="bg-white rounded-lg shadow hover:shadow-lg transition p-6">
              <div className="flex items-start justify-between mb-2">
                <h3 className="text-lg font-bold text-gray-800 flex-1">{module.title}</h3>
                <span className="text-xs bg-indigo-100 text-indigo-800 px-2 py-1 rounded">
                  {module.category}
                </span>
              </div>
              <p className="text-gray-600 text-sm mb-4">{module.description}</p>
              <div className="flex justify-between items-center text-xs text-gray-500">
                <span>{module.status}</span>
                <span>{new Date(module.updated_at).toLocaleDateString('id-ID')}</span>
              </div>
              <button className="mt-4 w-full bg-indigo-600 text-white py-2 rounded hover:bg-indigo-700 transition">
                Lihat Detail
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default ModuleLibrary;
