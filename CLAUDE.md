# Morning PT — notes for Claude Code

Free 15-minute, no-jump morning workout web app for men over 40. Hosted on GitHub Pages from `main` (root). Shared with family and friends by link and added to phone home screens.

## Rules
- Keep it free and simple: no login, no accounts, no subscription, no ads, no analytics or tracking.
- Progress is stored only in the browser's localStorage. Never send user data anywhere.
- Fuel tab: macro formulas come from the owner's video (calories = weight × 9 to lose fat, protein × 0.8, fat × 0.3, fiber 14 g per 1,000 cal, carbs = (cal − weight × 6) ÷ 4). Keep them unless the owner asks. Body weight and water are saved only on the phone. Nutrition content is general guidance, not medical advice.
- No jumping exercises. No equipment beyond a sturdy counter or chair.
- No voice/speech cues. The owner removed them on purpose; sound cues are beeps only.
- Plain HTML/CSS/JS in `index.html`. No framework, no build step, no package manager for the site itself.
- When app files change, bump `APP_VERSION` in `index.html` and `VERSION` in `service-worker.js` together. For user-facing changes, add a short entry at the top of `WHATS_NEW` in `index.html` with the same version (the test checks they match).
- Main targets: iPhone Safari (and home-screen app), Android Chrome.

## Testing
`python tests/smoke_test.py` (needs `pip install playwright` and `python -m playwright install chromium`).
GitHub Actions runs it on every push and pull request. Keep it passing; add a check for any bug you fix.

## Working style
Work on a branch and open a pull request. Merging to `main` publishes the live site.
