import { useForm } from 'react-hook-form';
import { CaseInput } from '../services/api';

interface InputFormProps {
  onSubmit: (data: CaseInput) => void;
  isLoading: boolean;
}

export const InputForm: React.FC<InputFormProps> = ({ onSubmit, isLoading }) => {
  const { register, handleSubmit, watch, formState: { errors } } = useForm<CaseInput>();
  
  const numIncidents = watch('num_incidents', 1);
  const hasWitnesses = watch('has_witnesses', false);

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-6 max-w-3xl mx-auto p-6">
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold mb-6">Case Information</h2>
        
        {/* Harassment Type */}
        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Type of Harassment *
          </label>
          <select
            {...register('harassment_type', { required: true })}
            className="w-full border rounded-md p-2"
          >
            <option value="">Select...</option>
            <option value="stalking">Stalking</option>
            <option value="threats">Threats</option>
            <option value="unwanted_contact">Unwanted Contact</option>
            <option value="unwanted_physical_contact">Unwanted Physical Contact</option>
            <option value="cyberstalking">Cyberstalking</option>
            <option value="other">Other</option>
          </select>
          {errors.harassment_type && (
            <p className="text-red-600 text-sm mt-1">This field is required</p>
          )}
        </div>

        {/* Number of Incidents */}
        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Number of Incidents *
          </label>
          <input
            type="number"
            {...register('num_incidents', { required: true, min: 1 })}
            className="w-full border rounded-md p-2"
            min="1"
          />
          <p className="text-sm text-gray-600 mt-1">
            How many separate times has the harassment occurred?
          </p>
          {errors.num_incidents && (
            <p className="text-red-600 text-sm mt-1">Please enter at least 1 incident</p>
          )}
        </div>

        {/* Incident Descriptions */}
        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Describe Each Incident *
          </label>
          {Array.from({ length: Math.min(numIncidents || 1, 10) }).map((_, i) => (
            <textarea
              key={i}
              {...register(`incident_descriptions.${i}`, { required: true })}
              className="w-full border rounded-md p-2 mb-2"
              rows={3}
              placeholder={`Incident ${i + 1}: Include date, what happened, any witnesses...`}
            />
          ))}
          <p className="text-sm text-gray-600 mt-1">
            Start with the MOST RECENT incident. Include dates, times, and specific details.
          </p>
        </div>

        {/* Days Since Last Incident */}
        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Days Since Most Recent Incident *
          </label>
          <input
            type="number"
            {...register('most_recent_incident_days_ago', { required: true, min: 0 })}
            className="w-full border rounded-md p-2"
            min="0"
          />
          <p className="text-sm text-gray-600 mt-1">
            How many days ago did the most recent incident occur?
          </p>
        </div>
      </div>

      {/* Evidence Section */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold mb-6">Evidence</h2>
        
        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            What evidence do you have? (Check all that apply)
          </label>
          <div className="space-y-2">
            {[
              { value: 'text_messages', label: 'Text Messages' },
              { value: 'emails', label: 'Emails' },
              { value: 'voicemails', label: 'Voicemails' },
              { value: 'social_media', label: 'Social Media Posts/Messages' },
              { value: 'photos_videos', label: 'Photos or Videos' },
              { value: 'witness_statements', label: 'Witness Statements' },
              { value: 'medical_records', label: 'Medical Records' },
              { value: 'security_footage', label: 'Security Camera Footage' },
            ].map(({ value, label }) => (
              <label key={value} className="flex items-center">
                <input
                  type="checkbox"
                  {...register('evidence_types')}
                  value={value}
                  className="mr-2"
                />
                <span>{label}</span>
              </label>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          <label className="flex items-center">
            <input
              type="checkbox"
              {...register('has_police_report')}
              className="mr-2"
            />
            <span>I have filed a police report</span>
          </label>
          
          <label className="flex items-center">
            <input
              type="checkbox"
              {...register('has_witnesses')}
              className="mr-2"
            />
            <span>I have witnesses</span>
          </label>
        </div>

        {hasWitnesses && (
          <div className="mb-4">
            <label className="block text-sm font-medium mb-2">
              Number of Witnesses
            </label>
            <input
              type="number"
              {...register('num_witnesses', { min: 0 })}
              className="w-full border rounded-md p-2"
              min="0"
            />
          </div>
        )}

        <div className="mb-4">
          <label className="flex items-center">
            <input
              type="checkbox"
              {...register('has_documentation')}
              className="mr-2"
            />
            <span>I have documentation (notes, logs, etc.)</span>
          </label>
        </div>
      </div>

      {/* Impact Section */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold mb-6">Impact on Your Life</h2>
        
        <div className="mb-4">
          <label className="flex items-center mb-2">
            <input
              type="checkbox"
              {...register('physical_violence_occurred')}
              className="mr-2"
            />
            <span className="font-medium">Physical violence occurred</span>
          </label>
          
          <label className="flex items-center mb-2">
            <input
              type="checkbox"
              {...register('threats_made')}
              className="mr-2"
            />
            <span className="font-medium">Threats were made</span>
          </label>
          
          <label className="flex items-center mb-2">
            <input
              type="checkbox"
              {...register('escalating_pattern')}
              className="mr-2"
            />
            <span className="font-medium">Behavior is escalating</span>
          </label>
        </div>

        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Impact on Daily Life *
          </label>
          <select
            {...register('impact_on_daily_life', { required: true })}
            className="w-full border rounded-md p-2"
          >
            <option value="">Select...</option>
            <option value="severe">Severe (can't sleep, work, or function normally)</option>
            <option value="moderate">Moderate (significant disruption to routine)</option>
            <option value="mild">Mild (some disruption but manageable)</option>
          </select>
        </div>

        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Describe Your Emotional Distress *
          </label>
          <textarea
            {...register('emotional_distress_description', { required: true })}
            className="w-full border rounded-md p-2"
            rows={4}
            placeholder="How has this affected you emotionally? (anxiety, fear, sleep problems, etc.)"
          />
          <p className="text-sm text-gray-600 mt-1">
            Be specific: Can't sleep? Afraid to leave home? Anxiety attacks? Changed your routine?
          </p>
        </div>
      </div>

      {/* Relationship Section */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-2xl font-bold mb-6">Relationship to Harasser</h2>
        
        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Prior Relationship *
          </label>
          <select
            {...register('prior_relationship', { required: true })}
            className="w-full border rounded-md p-2"
          >
            <option value="">Select...</option>
            <option value="stranger">Stranger</option>
            <option value="neighbor">Neighbor</option>
            <option value="coworker">Coworker</option>
            <option value="acquaintance">Acquaintance</option>
            <option value="former_friend">Former Friend</option>
            <option value="roommate">Roommate/Housemate</option>
            <option value="other">Other</option>
          </select>
          <p className="text-sm text-gray-600 mt-1">
            Note: If this is a current/former dating partner or family member, you may need a Domestic Violence Restraining Order instead.
          </p>
        </div>

        <div className="mb-4">
          <label className="flex items-center">
            <input
              type="checkbox"
              {...register('respondent_stopped_after_told')}
              className="mr-2"
            />
            <span>The person stopped when I asked them to stop</span>
          </label>
        </div>
      </div>

      {/* Submit Button */}
      <div className="flex justify-end">
        <button
          type="submit"
          disabled={isLoading}
          className="bg-blue-600 text-white px-8 py-3 rounded-md font-medium hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Analyzing...' : 'Analyze My Case'}
        </button>
      </div>

      {/* Disclaimer */}
      <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4">
        <p className="text-sm text-yellow-800">
          <strong>Disclaimer:</strong> This tool provides educational information only and is NOT legal advice. 
          The assessment is based on general legal requirements and cannot predict your specific case outcome. 
          For legal advice, consult with a licensed attorney or contact legal aid.
        </p>
      </div>
    </form>
  );
};

