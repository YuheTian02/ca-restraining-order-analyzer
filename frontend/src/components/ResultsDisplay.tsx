import { AnalysisResult } from '../services/api';

interface ResultsDisplayProps {
  result: AnalysisResult;
}

export const ResultsDisplay: React.FC<ResultsDisplayProps> = ({ result }) => {
  return (
    <div className="max-w-4xl mx-auto p-6 space-y-6">
      {/* Overall Assessment */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-3xl font-bold mb-4">Case Assessment: {result.overall_assessment}</h2>
        
        {/* Strength Meter */}
        <div className="mb-6">
          <div className="flex justify-between items-center mb-2">
            <span className="text-sm font-medium">Overall Strength Score</span>
            <span className="text-2xl font-bold">{result.strength_score.toFixed(1)}/100</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-4">
            <div
              className={`h-4 rounded-full ${
                result.strength_score >= 75 ? 'bg-green-600' :
                result.strength_score >= 50 ? 'bg-yellow-500' :
                'bg-red-500'
              }`}
              style={{ width: `${result.strength_score}%` }}
            />
          </div>
        </div>

        {/* Case Summary */}
        <div className="bg-gray-50 p-4 rounded">
          <p className="text-gray-700 whitespace-pre-line">{result.case_summary}</p>
        </div>
      </div>

      {/* Legal Requirements */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-2xl font-bold mb-4">Legal Requirements Analysis</h3>
        <p className="text-sm text-gray-600 mb-4">
          Based on California Code of Civil Procedure §527.6
        </p>
        
        <div className="space-y-4">
          {result.legal_requirements.map((req: any, idx: number) => (
            <div key={idx} className="border rounded-lg p-4">
              <div className="flex items-start justify-between mb-2">
                <div className="flex-1">
                  <h4 className="font-semibold text-lg">{req.requirement.name}</h4>
                  <p className="text-sm text-gray-600">{req.requirement.citation}</p>
                </div>
                <div className="flex items-center gap-2">
                  <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                    req.met ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
                  }`}>
                    {req.met ? '✓ Met' : '✗ Not Met'}
                  </span>
                  <span className="text-sm text-gray-600">
                    {(req.confidence * 100).toFixed(0)}% confidence
                  </span>
                </div>
              </div>
              
              <p className="text-gray-700 mb-2">{req.reasoning}</p>
              
              {req.evidence && req.evidence.length > 0 && (
                <div className="mt-2">
                  <p className="text-sm font-medium text-gray-700 mb-1">Evidence:</p>
                  <ul className="list-disc list-inside text-sm text-gray-600">
                    {req.evidence.map((e: string, i: number) => (
                      <li key={i}>{e}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Strengths */}
      {result.strengths.length > 0 && (
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-2xl font-bold mb-4 text-green-700">✓ Case Strengths</h3>
          <div className="space-y-3">
            {result.strengths.map((strength: any, idx: number) => (
              <div key={idx} className="border-l-4 border-green-500 pl-4">
                <h4 className="font-semibold">{strength.factor}</h4>
                <p className="text-gray-700 text-sm">{strength.explanation}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Weaknesses */}
      {result.weaknesses.length > 0 && (
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-2xl font-bold mb-4 text-orange-700">⚠ Areas of Concern</h3>
          <div className="space-y-4">
            {result.weaknesses.map((weakness: any, idx: number) => (
              <div key={idx} className="border-l-4 border-orange-500 pl-4">
                <h4 className="font-semibold">{weakness.concern}</h4>
                <p className="text-gray-700 text-sm mb-2">{weakness.reason}</p>
                <div className="bg-blue-50 p-3 rounded">
                  <p className="text-sm font-medium text-blue-900">How to improve:</p>
                  <p className="text-sm text-blue-800">{weakness.mitigation}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendations */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-2xl font-bold mb-4">Recommendations</h3>
        <ul className="space-y-2">
          {result.recommendations.map((rec: string, idx: number) => (
            <li key={idx} className="flex items-start">
              <span className="text-blue-600 mr-2">•</span>
              <span className="text-gray-700">{rec}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Next Steps */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-2xl font-bold mb-4">Next Steps</h3>
        <div className="space-y-4">
          {result.next_steps.map((step: any) => (
            <div key={step.step} className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">
                  {step.step}
                </div>
              </div>
              <div className="flex-1">
                <h4 className="font-semibold text-lg">{step.action}</h4>
                <p className="text-gray-700 text-sm mb-1">{step.details}</p>
                <p className="text-blue-600 text-sm font-medium">Timeline: {step.timeline}</p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Important Reminder */}
      <div className="bg-red-50 border-l-4 border-red-400 p-6">
        <h4 className="font-bold text-red-900 mb-2">⚠️ Important Legal Disclaimer</h4>
        <p className="text-red-800 text-sm">
          This assessment is based on general legal requirements and cannot predict your specific case outcome. 
          Judges have discretion, and each case is unique. This tool is for educational purposes only and is NOT legal advice. 
          For legal advice specific to your situation, consult with a licensed California attorney or contact legal aid organizations.
        </p>
        <div className="mt-3">
          <p className="text-sm font-medium text-red-900">Free Legal Aid Resources:</p>
          <ul className="text-sm text-red-800 mt-1 space-y-1">
            <li>• Legal Aid Foundation of Los Angeles (LAFLA): (213) 801-7991</li>
            <li>• LA Law Library: (213) 785-2529</li>
            <li>• California Courts Self-Help: courts.ca.gov</li>
          </ul>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex gap-4 justify-center">
        <button
          onClick={() => window.print()}
          className="bg-gray-600 text-white px-6 py-2 rounded-md hover:bg-gray-700"
        >
          Print Report
        </button>
        <button
          onClick={() => window.location.reload()}
          className="bg-blue-600 text-white px-6 py-2 rounded-md hover:bg-blue-700"
        >
          Analyze Another Case
        </button>
      </div>
    </div>
  );
};

