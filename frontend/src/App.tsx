import { useState } from 'react';
import { InputForm } from './components/InputForm';
import { ResultsDisplay } from './components/ResultsDisplay';
import { analyzeCase, CaseInput, AnalysisResult } from './services/api';

function App() {
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (data: CaseInput) => {
    setIsLoading(true);
    setError(null);
    
    try {
      const analysisResult = await analyzeCase(data);
      setResult(analysisResult);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'An error occurred while analyzing your case');
      console.error('Error analyzing case:', err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-blue-900 text-white py-6 shadow-lg">
        <div className="container mx-auto px-4">
          <h1 className="text-3xl font-bold">CA Legal Case Analyzer</h1>
          <p className="text-blue-200 mt-1">
            Free tool to assess civil harassment restraining order case strength
          </p>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
            <p className="text-red-800">{error}</p>
          </div>
        )}

        {!result ? (
          <InputForm onSubmit={handleSubmit} isLoading={isLoading} />
        ) : (
          <ResultsDisplay result={result} />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-gray-800 text-gray-300 py-8 mt-16">
        <div className="container mx-auto px-4 text-center">
          <p className="text-sm">
            Built for California Residents | Open Source | Not affiliated with CA courts
          </p>
          <p className="text-xs mt-2">
            This tool is for educational purposes only and does not constitute legal advice.
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;

