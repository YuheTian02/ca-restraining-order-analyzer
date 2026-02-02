# CA Legal Case Analyzer - Frontend

React + TypeScript frontend for the CA Legal Case Analyzer.

## Setup

```bash
# Install dependencies
npm install

# Run development server
npm run dev
```

## Build

```bash
npm run build
```

## Project Structure

```
src/
├── components/
│   ├── InputForm.tsx          # Case input form
│   └── ResultsDisplay.tsx     # Analysis results display
├── services/
│   └── api.ts                 # API client
├── types/
│   └── index.ts               # TypeScript interfaces
├── App.tsx                    # Main app component
└── main.tsx                   # Entry point
```

## Environment Variables

Create a `.env` file:

```env
VITE_API_URL=http://localhost:8000/v1
```

For production, update `VITE_API_URL` to your deployed backend URL.

## Technologies

- React 18
- TypeScript
- Vite
- TailwindCSS
- React Hook Form
- Axios

