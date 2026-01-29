import React, { useState, useEffect } from 'react';
import { predictSequence, getHistory, healthCheck } from './api';
const EXAMPLE_SEQUENCES = {
  promoter: "ATATATAAATGGCTAGCTGATCGATCGATCGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTA",
  enhancer: "GATAGATACAATGATACGTCGATACGTGATAGATACAATCGTACGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG",
  coding: "ATGGCTGAAAATTTTCGGAAAGGGCCCATGGCTGAAAATTTTCGGAAAGGGCCCATGGCTGAAAATTTTCGGAAAGGGCCCATGGCTGAAAATTGA"
};
function App() {
  const [sequence, setSequence] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [history, setHistory] = useState([]);
  const [serverStatus, setServerStatus] = useState('checking');
  useEffect(() => {
    checkServer();
    loadHistory();
  }, []);
  const checkServer = async () => {
    const response = await healthCheck();
    setServerStatus(response.success ? 'connected' : 'disconnected');
  };
  const loadHistory = async () => {
    const response = await getHistory(5);
    if (response.success) {
      setHistory(response.data);
    }
  };
  const validateSequence = (seq) => {
    return /^[ATGCatgc]*$/.test(seq);
  };
  const handleSequenceChange = (e) => {
    const value = e.target.value.toUpperCase();
    if (validateSequence(value) || value === '') {
      setSequence(value);
      setError('');
    } else {
      setError('Only A, T, G, C characters are allowed');
    }
  };
  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (sequence.length < 10) {
      setError('Sequence must be at least 10 nucleotides');
      return;
    }
    setLoading(true);
    setError('');
    setResult(null);
    const response = await predictSequence(sequence);
    
    if (response.success) {
      setResult(response.data);
      loadHistory();
    } else {
      setError(response.error);
    }
    
    setLoading(false);
  };
  const loadExample = (type) => {
    setSequence(EXAMPLE_SEQUENCES[type]);
    setError('');
    setResult(null);
  };
  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.9) return '#10b981';
    if (confidence >= 0.7) return '#f59e0b';
    return '#ef4444';
  };
  return (
    <div className="app">
      <header className="header">
        <div className="logo">
          <span className="dna-icon">🧬</span>
          <h1>BioMatch</h1>
        </div>
        <p className="tagline">AI-Powered DNA Sequence Classification</p>
        <div className={`status ${serverStatus}`}>
          <span className="status-dot"></span>
          {serverStatus === 'connected' ? 'API Connected' : 
           serverStatus === 'checking' ? 'Checking...' : 'API Disconnected'}
        </div>
      </header>
      <main className="main">
        <section className="input-section">
          <h2>Enter DNA Sequence</h2>
          
          <div className="examples">
            <span>Try examples:</span>
            <button onClick={() => loadExample('promoter')}>Promoter</button>
            <button onClick={() => loadExample('enhancer')}>Enhancer</button>
            <button onClick={() => loadExample('coding')}>Coding</button>
          </div>
          <form onSubmit={handleSubmit}>
            <textarea
              value={sequence}
              onChange={handleSequenceChange}
              placeholder="Paste your DNA sequence here (A, T, G, C only)..."
              rows={6}
              spellCheck={false}
            />
            
            <div className="sequence-info">
              <span>{sequence.length} nucleotides</span>
              {sequence.length >= 10 && (
                <span className="valid">✓ Valid length</span>
              )}
            </div>
            {error && <div className="error-message">{error}</div>}
            <button 
              type="submit" 
              className="submit-btn"
              disabled={loading || sequence.length < 10 || serverStatus !== 'connected'}
            >
              {loading ? (
                <>
                  <span className="spinner"></span>
                  Analyzing...
                </>
              ) : (
                'Classify Sequence'
              )}
            </button>
          </form>
        </section>
        {result && (
          <section className="result-section">
            <h2>Classification Result</h2>
            
            <div className="result-card">
              <div className="result-header">
                <span className="label-badge">{result.label}</span>
                <span 
                  className="confidence"
                  style={{ color: getConfidenceColor(result.confidence) }}
                >
                  {(result.confidence * 100).toFixed(1)}% confidence
                </span>
              </div>
              
              <div className="result-meta">
                <span>📏 {result.sequence_length} bp</span>
                <span>🕐 {new Date(result.timestamp).toLocaleTimeString()}</span>
              </div>
              {result.explanation && (
                <div className="explanation">
                  <h4>🔬 Analysis</h4>
                  <p>{result.explanation}</p>
                </div>
              )}
            </div>
          </section>
        )}
        {history.length > 0 && (
          <section className="history-section">
            <h2>Recent Classifications</h2>
            <div className="history-list">
              {history.map((item, index) => (
                <div key={index} className="history-item">
                  <span className="history-label">{item.label}</span>
                  <span className="history-confidence">
                    {(item.confidence * 100).toFixed(0)}%
                  </span>
                  <span className="history-length">{item.sequence_length} bp</span>
                </div>
              ))}
            </div>
          </section>
        )}
      </main>
      <footer className="footer">
        <p>BioMatch v1.0 • CNN + LSTM Deep Learning • Groq LLM Explanations</p>
      </footer>
    </div>
  );
}
export default App;