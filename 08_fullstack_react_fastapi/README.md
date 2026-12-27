# Assignment — Connect React Frontend and FastAPI Backend

This is the integrated version of the React student list and FastAPI API.

## Backend deployment
1. Create GitHub repository `student-api-fullstack`.
2. Copy the contents of `backend/` to the repository root and push.
3. Deploy it on Render as a Web Service:
   - Root Directory: blank
   - Build: `pip install -r requirements.txt`
   - Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. In Render → Environment, add `FRONTEND_ORIGIN` with your Vercel origin, for example `https://your-app.vercel.app` (no trailing slash). Save and redeploy.

## Frontend deployment
1. Create a Vite React project:
```bash
npm create vite@latest student-dashboard -- --template react
cd student-dashboard
npm install
```
2. Copy this folder's `frontend/src/App.jsx` and `frontend/src/App.css` into the matching Vite `src/` paths.
3. Create `.env` in the Vite project root:
```env
VITE_API_URL=https://YOUR-RENDER-SERVICE.onrender.com
```
Use the actual Render service URL; do not include `/students` at the end.
4. Test and build:
```bash
npm run dev
npm run build
```
5. Push the Vite project to GitHub and import it into Vercel. Use Vite, `npm run build`, output `dist`.
6. Copy the Vercel deployment origin into Render's `FRONTEND_ORIGIN`, save and redeploy the backend.
7. In Vercel → Project → Settings → Environment Variables, add `VITE_API_URL` with the Render base URL for Production (and Preview if needed). Redeploy frontend after changing environment variables.

## Verify
- Open `https://YOUR-RENDER-SERVICE.onrender.com/students`; it should return JSON with a `students` array.
- Open your Vercel site; it should display the student list.
- If the Render free service has been sleeping, the first request may take a little while.

## Troubleshooting
- Browser CORS error: exact Vercel origin must be in `FRONTEND_ORIGIN`; no trailing slash; redeploy backend.
- `Failed to fetch`: confirm Render URL, service health and browser console/network tab.
- Vite environment variable missing: variable must start with `VITE_`; redeploy after changing it.
