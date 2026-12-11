# Morning PT — Developer Handoff

**Latest prepared release:** Version 6.0 — Sound Only  
**Repository:** https://github.com/fastmx247/Morning-PT  
**App address:** https://fastmx247.github.io/Morning-PT/  
**Version 6 update address:** https://fastmx247.github.io/Morning-PT/?v=6

This document summarizes the project conversation and the generated app files. The latest version 6 ZIP, HTML, manifest and service worker were inspected for this handoff. The live repository and deployment were not rechecked. Anything labeled **unconfirmed** should not be treated as an established requirement or working feature.

## 1. Goal

Morning PT is a free, simple, military-style calisthenics workout app intended primarily for men over 40 who want to exercise for 15 minutes before work. The owner wanted an alternative to paying for access to Muscle Booster (musclebooster.io), with a focus on consistency, strength, mobility, core stability and controlled, low-impact movements. No jumping and no specialized exercise equipment are required; a stable counter, bench or chair can assist with some exercises.

The app should be easy to share by text message and use on a phone like an installed app, without an App Store download, TestFlight, a subscription or a complicated setup. It is an independent workout app, not a copy of Muscle Booster's software or paid content.

## 2. Features

### Must-have / current agreed scope

- A nominal 15-minute session: three rounds of five exercises, with 40 seconds of work and 20 seconds of rest per exercise (including the last rest).
- No jumping; controlled movements with simple form instructions.
- Large, readable timer; current exercise, round and exercise number; remaining total time; interval progress bar.
- Start, Pause, Next, Reset Workout and completion/restart controls.
- A prominent **Coming up next** box during rest, showing the next exercise so users can prepare.
- Sound-only cues in the latest requested release: start tone, lower rest tone, three countdown beeps in the last three seconds of each interval, and a completion chime.
- Sound on/off, Test Sound, and three selectable sound styles: Classic Beep, Drill Tone and Soft Chime. Sound preferences are saved locally.
- Mobile-friendly interface; open from a web link and add to the iPhone or Android home screen.
- No paid access or app login required for the current design.

### Standard circuit (implemented)

| Order | Exercise | Basic instruction |
| --- | --- | --- |
| 1 | Incline push-ups | Hands on a stable counter or bench; keep body straight and lower under control. |
| 2 | Bodyweight squats | Feet shoulder-width; hips back; heels down; lower to a comfortable depth. |
| 3 | Forearm plank | Elbows under shoulders; brace core, keep hips level and breathe; knees down if needed. |
| 4 | Reverse lunges | Step backward, lower under control, return to standing and alternate legs; use support if needed. |
| 5 | Dead bugs | Lie on back, lower opposite arm and leg slowly, return and alternate; avoid arching the back. |

### Nice-to-have / discussed but not implemented in the latest app

- Visual exercise demonstrations. The owner specifically wanted to see how movements are performed. A separate illustrated wall poster was created; version 6 has written instructions, not built-in exercise images or animations.
- Easier/mobility-focused routines for stiff or fatigued mornings. Earlier advice proposed chair squats, glute bridges, plank, dead bugs and, in the five-movement version, incline push-ups. The poster uses a four-movement mobility option. The exact format for an in-app alternate circuit is **unconfirmed**.
- Suggested weekly rotation: Monday standard, Tuesday easy/form, Wednesday standard, Thursday mobility/core, Friday standard, Saturday walk/stretch, Sunday rest. This was advice and poster content, not an automated in-app schedule.
- A custom domain was discussed but not required; no custom domain was confirmed.
- Natural-sounding spoken coaching could be revisited later. **Do not restore voices in the current release.** The owner explicitly requested removing them after poor results. Earlier voice selectors and device text-to-speech experiments are historical, not active requirements.

No workout history, streaks, accounts, calorie counter, health integration, analytics dashboard or other tracking feature was requested or implemented.

## 3. Users and access

- **Owner/maintainer:** GitHub account `fastmx247` owns the repository. Earlier GitHub metadata reported admin permissions and a public repository with `main` as the default branch. The owner manually uploads/commits updates.
- **Regular users:** The owner and other people with whom the app link is shared. Men over 40 are the primary intended audience; no age verification or enrollment is implemented.
- **App login:** None. No passwords, user accounts, authentication, registration or admin dashboard exist in the app. The GitHub login is for repository maintenance only, not workout use.
- **Devices:** iPhone (Safari), Android (Chrome; Samsung Internet was also discussed), and desktop browsers. The owner reported testing on iPhone and PC. Android compatibility was described but actual Android testing is **unconfirmed**.
- **Access level:** Public web app; no separate app-level admin versus regular-user permissions. Anyone with access to the public page can use the same workout controls.

## 4. Location tracking and device access

There is no geographic location tracking in the generated app. No GPS, location permissions, geofencing, device fingerprinting or location history was requested or implemented. No location-specific behavior is needed for the workout.

Users visit the GitHub Pages URL in their browser, or open an installed home-screen shortcut. The app does not intentionally collect a device identifier or record which device a person uses. Hosting/browser infrastructure may handle ordinary network metadata (see section 6).

Installation instructions:

- **iPhone:** Open the hosted URL in Safari, tap Share, select Add to Home Screen, name it Morning PT and tap Add.
- **Android:** Open the hosted URL in Chrome, tap the three-dot menu, select Add to Home screen (or an install option if offered), and confirm. Samsung Internet: menu > Add page to > Home screen.
- **Desktop:** Open the hosted URL directly in a browser.

The original downloaded HTML/ZIP approach did not expose the required Safari/home-screen options on the owner's iPhone. This is why the project moved to a hosted web page. No native app or TestFlight is needed.

## 5. Storage and hosting

The app is a static website. Source files are maintained in the GitHub repository above and intended to be served through GitHub Pages. The chosen deployment instructions were Settings > Pages > Deploy from a branch > `main` > `/(root)` > Save. The earlier repository was confirmed public; the current Pages settings and deployed commit are **unconfirmed** in this handoff.

The app runs in the user's browser or home-screen web app. It has no application server, database or separate cloud storage service. Updates were delivered as downloadable ZIP archives containing the source files, which the owner extracts and uploads into the repository root. Previous direct GitHub connector write attempts failed with HTTP 403 (Resource not accessible by integration), even though repository metadata was readable. The owner reported that the next-exercise/voice update worked after manual upload. Deployment of version 6 is **unconfirmed**.

A custom domain or subdomain could be added to GitHub Pages later. DNS/CNAME setup was discussed; no purchased domain, configured DNS record or active custom domain was confirmed.

## 6. Data, retention and privacy

### Data actually stored by version 6

| Data | Where | Retention |
| --- | --- | --- |
| Selected sound style (`morningPTSoundStyle`) | Browser localStorage | No programmed expiration; until changed or site data is cleared/evicted. |
| Sound enabled/disabled (`morningPTSoundOn`) | Browser localStorage | Same; stored as `1` or `0`. |
| Current round, exercise, rest/work state, time remaining and elapsed time | JavaScript memory | Current page session only; reset or reload loses the session. |
| App source and commit history | GitHub repository | No project-specific retention policy was established. |
| Website files/browser cache and service worker registration | Browser-managed site storage | Browser-controlled; version 6 attempts to delete old Cache Storage entries on activation. |

Historical version 5 saved `morningPTVoiceName` in localStorage. Version 6 no longer reads it; an existing installation may still retain that old preference until cleared. No migration/cleanup for that key was implemented.

### Privacy boundaries

- No names, emails, passwords, health records, body measurements, GPS data, workout history or payment details are intentionally collected by the app.
- No analytics scripts, tracking cookies, advertising SDKs, third-party APIs or database writes appear in the generated version 6 app code.
- The app's sound cues are generated locally, not sent to a voice service. No microphone permission or recordings are used.
- GitHub Pages and browsers may process ordinary request information such as IP addresses or user agents. Provider logging and retention are **unconfirmed**; this handoff does not claim that the hosting service collects nothing.
- Preferences are device/browser/site-specific, not synced between users or devices. No project-specific privacy policy or deletion workflow was discussed. Public repository contents should not include secrets or personal health data.

## 7. Technical decisions

### Made so far

| Area | Decision |
| --- | --- |
| Frontend | Plain HTML, CSS and JavaScript; all app styling and logic inline in `index.html`. |
| Libraries/build | No framework, third-party runtime library, package manager or build step in the generated files. |
| Hosting | GitHub Pages; public repository, `main` branch, root-directory deployment instructions. |
| Mobile installation | Web app manifest and Apple web-app meta tags; home-screen installation via browser. No native iOS/Android build. |
| Timer | JavaScript `setInterval` with one-second ticks; fixed 40/20 intervals and three rounds. |
| Audio | Browser Web Audio API (`AudioContext` / `webkitAudioContext`), oscillators and gain envelopes; three sound patterns. Audio context is initialized/resumed on user interaction. |
| Settings | Browser localStorage for sound preferences. |
| Service worker | Version 6 uses network-first requests with a cache fallback and cache cleanup; registered as `service-worker.js?v=6`. |
| Versioning | Visible version label, versioned service-worker registration and manifest launch URL (`./?v=6`). |

Earlier versions tried the Web Speech API with style presets, then actual device voice selection. The user found female/coach presets sounded alike, deep coach sounded dated, and some devices did not play speech. Those features were removed in version 6. No external paid voice API was integrated.

### Still open

- Whether to improve the static web app or eventually use a different architecture. No framework/backend/native-app migration was approved.
- Proper offline support and a safe update/cache strategy; see technical findings below.
- Whether to supply a custom icon, alternate workouts, visual instructions or recorded coaching in later releases.
- Whether the app should support locked-screen/background timing and audio. No such behavior was promised or verified.
- No automated test suite, CI workflow, license, privacy policy or formal release process was established.

## 8. Files created

### Repository files in the latest release ZIP

| File | Purpose |
| --- | --- |
| `index.html` | Complete app UI, exercise list, form tips, timer, next-exercise display, sounds, saved preferences, and version label. |
| `manifest.json` | App name, description, standalone display, theme/background colors, relative scope and launch URL. The icons array is empty. |
| `service-worker.js` | Network-first fetch handler and cache cleanup; intended to reduce stale versions. |
| `README.md` | Project description, features, sound options, troubleshooting and exercise list. |
| `.gitignore` | Excludes common OS/editor files, logs, temporary directories and possible future Node/build outputs. Optional for this static app. |

### Historical deliverables (not additional runtime dependencies)

| File | Purpose |
| --- | --- |
| `military_morning_workout_app.zip` | Original three-file timer web app package (`index.html`, `manifest.json`, `service-worker.js`). |
| `morning_pt_iphone_app.html` | Single-file iPhone-friendly attempt before hosted deployment. |
| `morning_pt_workout_guide_for_men.png` | Printable illustrated Morning PT wall poster with standard circuit, mobility option, form rules and weekly rotation. |
| `Morning-PT-repo-files.zip` | Initial five-file GitHub Pages upload package. |
| `Morning-PT-voice-update.zip` | Added next-exercise prompt, voice announcements and tones (cache v2). |
| `Morning-PT-better-voice-update.zip` | Added voice style presets and preview button (v3). |
| `Morning-PT-voice-fix-update.zip` | Added version 4.0 label, audio initialization, voice status and cache changes. |
| `Morning-PT-device-voices-update.zip` | Version 5.0; actual device voice dropdown, preview and saved selection. |
| `Morning-PT-sound-only-update.zip` | **Latest prepared source package**, version 6.0; removes speech and uses sound-only cues. |
| `Morning-PT-Developer-Handoff.md` | This handoff document. |

Several ZIPs also had extracted/staging directories with matching names and copies of the individual files. Use version 6 as the starting point unless the live repository has newer changes. Do not upload the ZIP itself as the website: extract it and put its five files in the repository root. Suggested latest commit message: `Replace voice cues with sound-only cues`.

## 9. Open questions and unresolved issues

### Confirmed implementation findings from version 6 source review

These are developer findings, not additional user-approved features. No fixes were applied as part of this summary.

- **Timer accuracy:** `tick()` decrements the counter to zero, then waits for the following one-second tick to advance. There are 30 work/rest intervals, so an uninterrupted run takes roughly 930 seconds (15:30), rather than the intended 900 seconds, even before browser scheduling delays. `Next` skips an interval without adjusting elapsed time. Fix and test the timing/progress accounting.
- **Completion/skip edge cases:** `Next` is still enabled after completion; advancing again can display an invalid round or cause inconsistent completion/restart behavior. Guard completed state. The final rest displays “Workout complete” as the next item before actual completion; verify intended wording.
- **Offline support:** The version 6 service worker does not populate its cache. Its cache fallback therefore does not guarantee offline operation, and it removes prior caches. Offline operation is **unconfirmed** and should not be advertised as working. Cache cleanup currently targets all caches other than its own name, not just Morning PT caches; this could affect other apps on the same origin.
- **Audio reliability:** The new tones avoid speech issues, but real-device testing of version 6 is **unconfirmed**. The browser can suspend audio or timers, especially with the screen locked or app backgrounded. Test in Safari, installed iPhone web app, Android Chrome and desktop. Audio test patterns may continue briefly after reset because scheduled test callbacks/tones are not canceled.
- **PWA installation:** The manifest has no custom icons; Android may offer a shortcut rather than full installation depending on browser behavior. Existing home-screen installs may retain old launch URLs or cached versions. The owner previously observed a missing new Test Voice button on iPhone while it appeared on PC.
- **Persistence:** localStorage access is not guarded against storage restrictions. No resume-after-reload feature exists. The old speech preference can remain in storage.

### Product questions / verification still needed

- Has version 6 been uploaded, successfully deployed and tested by the owner? **Unconfirmed.** The latest user instruction was to remove voices, and the package was generated in response; success of the earlier next-exercise update was confirmed, not this latest one.
- Should warm-up and cooldown be included within the 15 minutes? They were discussed in an earlier longer workout, but are not separate intervals in version 6.
- Should an alternate easy/mobility workout be selectable in the app? If so, decide the exercise count and timings; the poster and earlier text differ.
- Should the wall poster or step-by-step illustrations be incorporated into the app? No integration has been done.
- Should there be a custom domain, an app icon, reliable offline use or screen-awake support? These are not approved additions at this point.
- Does the owner want any workout logging or health data in the future? No such requirement currently exists. Avoid introducing accounts, tracking or cloud data without an explicit decision.
- Should recorded or higher-quality speech ever be revisited? Deferred by the owner; leave sound-only as the active default.

## Handoff priorities

Preserve the simple no-subscription, no-login, no-jump workout experience. Verify the actual repository and deployed version before changing files. Start with the version 6 source if it is still current, address timer/state and caching defects, and test sound and updates on real phones. Keep any proposed new features separate from confirmed requirements and ask the owner before expanding scope.
