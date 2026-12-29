/* Refreshes the leaderboard from data/leaderboard.json.
   A page renders first from leaderboard-data.js, the copy embedded at build time; this replaces it when the same kind of
   payload can be fetched, so an update of that one file reaches every page and no page is edited.  When the file cannot be
   read, or is not a payload this site understands, the embedded copy stays.  Plain script, no framework, no build step. */
(function () {
  'use strict';
  const SOURCES = ['data/leaderboard.json'];
  const SCHEMAS = ['egohoir.presentation.leaderboard.v3'];
  const TIMEOUT_MS = 5000;

  // A payload is taken only whole: every track must name a view it can show.
  function usable(data) {
    if (!data || SCHEMAS.indexOf(data.schema) < 0 || !Array.isArray(data.registry) || !data.tracks) return false;
    // A cached payload from before a track launch must not replace the current tabs.
    const embedded = window.LEADERBOARD_DATA && window.LEADERBOARD_DATA.tracks;
    const keys = Object.keys(data.tracks);
    if (embedded && (Object.keys(embedded).length !== keys.length || keys.some(key => !embedded[key]))) return false;
    for (let i = 0; i < keys.length; i++) {
      const track = data.tracks[keys[i]];
      if (!track || !track.views || !track.default_view || !track.views[track.default_view]) return false;
    }
    return keys.length > 0;
  }

  async function refresh() {
    for (const source of SOURCES) {
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
      try {
        const response = await fetch(source, { cache: 'no-store', signal: controller.signal });
        if (!response.ok) continue;
        const data = await response.json();
        if (usable(data)) {
          window.LEADERBOARD_DATA = data;
          document.dispatchEvent(new CustomEvent('egohoir:data', { detail: data }));
          return;
        }
      } catch (error) {
        // the next source, if there is one; otherwise the embedded copy stays
      } finally {
        clearTimeout(timer);
      }
    }
  }

  function start() {
    if (window.fetch) refresh();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
