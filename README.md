# sajadabvi.github.io

Personal website for Sajad Abavisani - Ph.D. in Electrical & Computer Engineering, Georgia Tech.

## Features

- **Responsive Design**: Mobile-first approach with collapsible hamburger menu on mobile devices
- **Desktop Navigation**: Horizontal tab navigation on desktop screens (≥768px)
- **Modern UI**: Clean, professional design with smooth animations
- **Accessibility**: ARIA labels, keyboard navigation, and skip-to-content links
- **Fast Loading**: Optimized CSS and JavaScript for quick page loads

## Testing Locally

To test the website locally:

1. **Start a local static server** from the project root:
   ```bash
   python3 -m http.server 8000
   ```

2. **Open the site** at [http://localhost:8000](http://localhost:8000) in your browser.

3. **Test mobile view**:
   - Open Chrome DevTools (F12)
   - Click the device toolbar button (or press `Ctrl+Shift+M` / `Cmd+Shift+M`)
   - Select a mobile device or resize to < 768px width
   - The hamburger menu should appear and work smoothly

4. **Test desktop view**:
   - Resize the browser window to ≥ 768px width
   - The hamburger menu should disappear
   - Navigation links should appear horizontally in the header

5. **Stop the server** with `Ctrl+C` when finished.

## Structure

- `/styles/custom.css` - All CSS styling with mobile-first approach
- `/scripts/navigation.js` - Navigation functionality (hamburger menu toggle)
- `/index.html` - Homepage (includes research & publications list)
- `/projects/` - Project portfolio
- `/resume/` - CV and resume
- `/blog/` - Blog posts (each post in `/blog/<slug>/`)
- `/contact/` - Contact information
- `/photography/` - Photography portfolio

## AI Agent Files

- `/llms.txt` - Candidate summary for AI agents and recruiting tools (edit by hand)
- `/resume/index.md`, `/projects/index.md` - Markdown copies of those pages. After editing either page, run `python3 scripts/build_agent_files.py`
- `/index.html` - JSON-LD profile data in the `<head>` (edit by hand)
- `/robots.txt`, `/sitemap.xml` - Crawler access and page list; add new pages to the sitemap

## Deployment

This site is deployed on GitHub Pages. Any commits to the `main` branch will automatically update the live site.

## Browser Compatibility

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

© 2025 Sajad Abavisani. All rights reserved.
