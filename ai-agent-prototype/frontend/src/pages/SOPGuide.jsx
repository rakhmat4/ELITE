import React, { useState, useEffect } from 'react';
import axios from 'axios';

const SOPGuide = () => {
  const [sops, setSops] = useState([]);
  const [selectedSop, setSelectedSop] = useState(null);
  const [loading, setLoading] = useState(true);
  const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  useEffect(() => {
    fetchSOPs();
  }, []);

  const fetchSOPs = async () => {
    try {
      const response = await axios.get(`${apiUrl}/api/v1/sop/`);
      setSops(response.data);
      if (response.data.length > 0) {
        setSelectedSop(response.data[0]);
      }
    } catch (error) {
      console.error('Error fetching SOPs:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white rounded-lg shadow p-6">
        <h1 className="text-3xl font-bold text-gray-800 mb-2">📋 SOP & Panduan Operasional</h1>
        <p className="text-gray-600">Standar Operasional Prosedur dan Do's & Don'ts untuk setiap keputusan</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* SOP List */}
        <div className="lg:col-span-1 bg-white rounded-lg shadow p-4 h-fit">
          <h3 className="text-lg font-bold mb-4">Daftar SOP</h3>
          <div className="space-y-2">
            {loading ? (
              <p className="text-gray-500">Loading...</p>
            ) : (
              sops.map(sop => (
                <button
                  key={sop.id}
                  onClick={() => setSelectedSop(sop)}
                  className={`w-full text-left px-4 py-3 rounded-lg transition ${
                    selectedSop?.id === sop.id
                      ? 'bg-indigo-600 text-white'
                      : 'bg-gray-100 text-gray-800 hover:bg-gray-200'
                  }`}
                >
                  <div className="font-semibold text-sm">{sop.title}</div>
                </button>
              ))
            )}
          </div>
        </div>

        {/* SOP Detail */}
        <div className="lg:col-span-3">
          {selectedSop ? (
            <div className="bg-white rounded-lg shadow p-8 space-y-6">
              <div>
                <h2 className="text-3xl font-bold text-gray-800 mb-2">{selectedSop.title}</h2>
                <p className="text-gray-600">{selectedSop.description}</p>
              </div>

              {/* Steps */}
              <div>
                <h3 className="text-2xl font-bold text-gray-800 mb-4">📝 Langkah-langkah Prosedur</h3>
                <ol className="space-y-3">
                  {selectedSop.steps && selectedSop.steps.map((step, idx) => (
                    <li key={idx} className="flex items-start space-x-4">
                      <div className="bg-indigo-600 text-white w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 font-bold">
                        {idx + 1}
                      </div>
                      <div className="pt-1 text-gray-700">{step}</div>
                    </li>
                  ))}
                </ol>
              </div>

              {/* Do's and Dont's */}
              {selectedSop.do_and_donts && (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div className="bg-green-50 border-2 border-green-300 rounded-lg p-6">
                    <h4 className="text-xl font-bold text-green-800 mb-4">✅ YANG BOLEH DILAKUKAN</h4>
                    <ul className="space-y-2">
                      {selectedSop.do_and_donts.do && selectedSop.do_and_donts.do.map((item, idx) => (
                        <li key={idx} className="text-green-700 flex items-start space-x-2">
                          <span className="text-green-600 mt-1">✓</span>
                          <span>{item}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                  <div className="bg-red-50 border-2 border-red-300 rounded-lg p-6">
                    <h4 className="text-xl font-bold text-red-800 mb-4">❌ YANG TIDAK BOLEH DILAKUKAN</h4>
                    <ul className="space-y-2">
                      {selectedSop.do_and_donts.dont && selectedSop.do_and_donts.dont.map((item, idx) => (
                        <li key={idx} className="text-red-700 flex items-start space-x-2">
                          <span className="text-red-600 mt-1">✕</span>
                          <span>{item}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              )}
            </div>
          ) : (
            <div className="bg-white rounded-lg shadow p-8 text-center text-gray-500">
              Pilih SOP dari daftar untuk melihat detail
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default SOPGuide;
