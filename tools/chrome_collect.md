# Collecting competitor posts in Chrome (for comment picks)

Since Dec 1, 2026 the watchlist accounts are read in Jim's own Chrome (Claude in Chrome), which is signed in to
Instagram. This replaced Windsor's `instagram_public` connector. It only reads public pages: never like, follow,
comment, message or click anything else, and never call Instagram's internal `/api/` endpoints. Just open pages and
read them.

Load the Chrome tools in one ToolSearch call:
`select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__tabs_close_mcp`
Call `tabs_context_mcp`, open one new tab with `tabs_create_mcp` and do everything in it (tabId is a NUMBER).
Close it at the end.

## For each handle in the active (not PAUSED) niches of WATCHLIST.md

1. Navigate to `https://www.instagram.com/<handle>/` and run the PROFILE snippet. It returns the exact follower count
   and the first 12 grid posts in order, with pinned posts marked.
2. Skip pinned posts. Open the remaining posts in grid order (newest first) and run the POST snippet on each.
   Stop for that handle as soon as a post is older than 26 hours, or after 3 posts.
3. Add `profile_username` and `profile_followers_count` from step 1 to each post row.
4. Wait about 2 seconds between page loads. If Instagram shows a login wall, a "Try again later" / rate-limit page,
   or a challenge, stop collecting, keep what you have, and say in the report which handles were skipped.

Save all rows as a JSON list to a scratch file, then run `python tools/comment_picks.py <file> --per-niche 8`.
Fields per row: profile_username, profile_followers_count, media_id (use the shortcode), media_timestamp,
media_type, media_permalink, media_like_count, media_comments_count, media_caption.

## PROFILE snippet
```javascript
await new Promise(r => setTimeout(r, 2500));
const handle = location.pathname.split('/')[1].toLowerCase();
const followers = Number((document.querySelector('header span[title]')?.title || '').replace(/,/g, '')) || null;
const links = [...document.querySelectorAll('main a[href*="/p/"], main a[href*="/reel/"]')].slice(0, 12).map(a => ({
  url: a.href.replace(/\/[^/]+\/(p|reel)\//, '/$1/'),
  pinned: !!a.querySelector('svg[aria-label*="inned"]')
}));
JSON.stringify({ handle, followers, links })
```
If `followers` is null or `links` is empty, the page didn't load or the layout changed: reload once, then inspect
the header and fix the selector (note the change in the report).

## POST snippet
```javascript
await new Promise(r => setTimeout(r, 2500));
const num = s => { if (!s) return null; s = s.replace(/,/g, ''); const m = s.match(/([\d.]+)\s*([KkMm]?)/); if (!m) return null;
  return Math.round(parseFloat(m[1]) * ({ k: 1e3, m: 1e6 }[m[2].toLowerCase()] || 1)); };
const d = document.querySelector('meta[property="og:description"]')?.content || document.querySelector('meta[name="description"]')?.content || '';
const code = location.pathname.split('/').filter(Boolean).pop();
JSON.stringify({
  media_id: code,
  media_permalink: location.href.split('?')[0],
  media_type: location.pathname.startsWith('/reel/') ? 'VIDEO' : 'IMAGE',
  media_timestamp: document.querySelector('time[datetime]')?.getAttribute('datetime'),
  media_like_count: num((d.match(/^([\d,.]+[KkMm]?)\s+likes?/) || [])[1]),
  media_comments_count: num((d.match(/([\d,.]+[KkMm]?)\s+comments?/) || [])[1]),
  media_caption: ((d.match(/:\s*"([\s\S]*)"\.?\s*$/) || [])[1] || '').slice(0, 600)
})
```
Reels: open them as `https://www.instagram.com/p/<shortcode>/`, not `/reel/`. The /reel/ URL redirects to the
/reels/ viewer, which has no `time[datetime]` (timestamp comes back empty). Set media_type VIDEO yourself for
grid links that were /reel/. (Found Dec 7, 2026.)
A post with likes hidden returns `media_like_count: null`; that's fine (the ranker treats it as 0).
Tested Dec 1, 2026 on @dailystoic: followers 3,445,004, 3 pinned posts detected, post likes/comments/date/caption read.
