# Assignment — Deploy React with Vercel

## Create the Vite app
Install Node.js LTS first. In terminal:
```bash
npm create vite@latest prabhu-portfolio -- --template react
cd prabhu-portfolio
npm install
```
Replace the generated `src/App.jsx` and `src/App.css` with the files in this folder (copy them into the same paths). Keep the generated `package.json` and `index.html`.
Run:
```bash
npm run dev
npm run build
```
Open the local URL printed by Vite. Stop the dev server with Ctrl+C.

## GitHub and Vercel
```bash
git init
git add .
git commit -m "Create React portfolio"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/react-vercel-portfolio.git
git push -u origin main
```
Create the GitHub repository first as an empty repository. Then sign in to Vercel, choose Add New → Project, import this repository, and deploy.
For a standard Vite app: Framework Preset `Vite`, Root Directory `.`, Build Command `npm run build`, Output Directory `dist`, Install Command `npm install`.
After deployment, copy the real Vercel URL. Change a heading, commit and push; Vercel should automatically redeploy.
