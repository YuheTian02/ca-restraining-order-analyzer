import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface CaseInput {
  harassment_type: string;
  num_incidents: number;
  incident_descriptions: string[];
  most_recent_incident_days_ago: number;
  evidence_types: string[];
  has_police_report: boolean;
  has_witnesses: boolean;
  num_witnesses: number;
  has_documentation: boolean;
  prior_relationship: string;
  physical_violence_occurred: boolean;
  threats_made: boolean;
  impact_on_daily_life: string;
  emotional_distress_description: string;
  respondent_stopped_after_told: boolean;
  escalating_pattern: boolean;
}

export interface AnalysisResult {
  overall_assessment: string;
  strength_score: number;
  evidence_score: number;
  legal_requirements: any[];
  strengths: any[];
  weaknesses: any[];
  recommendations: string[];
  next_steps: any[];
  case_summary: string;
}

export const analyzeCase = async (caseInput: CaseInput): Promise<AnalysisResult> => {
  const response = await apiClient.post<AnalysisResult>('/analyze', caseInput);
  return response.data;
};

export const getLegalRequirements = async () => {
  const response = await apiClient.get('/requirements');
  return response.data;
};

