# PLAN — news-image-20261129 "Sum up 29 November's world news in one image"

## Anchor

`makefun anchor 6d99f662866af039003d2cbac6527077a5ad87f4 round 34380360`

## Competition facts

- Competition: news-image-20261129 — "Sum up 29 November's world news in one image"
- Prize pool: $100, top 50 share, $0 entry fee, escrow funded on Solana
- Entries close: 2026-12-01T00:00:00Z (07:00 WIB 1 Dec 2026)
- Blind round 1 cutoff: 2026-11-29T12:00:00Z (19:00 WIB 29 Nov 2026)
- Results due: 2026-12-14T08:00:00Z
- Account: @daring-badger-65
- GitHub owner: yzrzlwirmansyah
- Repo: newsimage29 (~/workspace/makefun/newsimage29)
- Kit dir: ~/workspace/makefun/news-image-20261129-kit/news-image-20261129-kit/
- Entry: Python 3.13 stdlib-only main.py at the repo root that writes a deterministic
  1024x1024 PNG of at most 1 MiB to $MAKEFUN_OUTPUT_DIR/entry.png, no network at runtime
- License: MIT

## Verified news — Sunday 29 November 2026

(All facts below are stated exactly as written here — no invented numbers,
no hype, attribute claims as claims. Nothing from other days.)

1. LEAD — SPAIN VOTES: Spaniards vote today in a snap general election, more
   than 38 million voters, all 350 Congress seats at stake, 176 needed for a
   majority. Polls open 09:00-20:00 local time; first results expected tonight.
   Final polls put the conservative People's Party (PP, Alberto Nunez Feijoo)
   at about 31-32%, the Socialists (PSOE, Pedro Sanchez) at about 29-31%, and
   the far-right Vox at about 17-19%; PP and Vox together are projected at
   roughly 190 seats. If that holds, the far right would enter national
   government for the first time since Franco's death in 1975. Campaign
   fought over housing and immigration. (State polls as polls; NO winner —
   results are not in yet.)

2. MYANMAR — WEDDING STRIKE: Myanmar military airstrikes on Saturday, first
   reported by AFP on Sunday 29 Nov: a wedding venue in Moe Bye district
   (Shan/Karenni border) was bombed, killing 21 people including five
   children, with more than 40 wounded; a market in Mrauk-U, Rakhine state,
   was hit, killing nine. At least 30 killed in three strikes in all. The
   wedding was for two people displaced by the civil war. This came a week
   after the International Court of Justice found Myanmar committed genocide
   against the Rohingya.

3. CHINA — TAIWAN: China insisted on "reunification" after Taiwan's governing
   party made gains in the local elections (held 28 Nov).

4. YEMEN / SAUDI: Houthi forces say they fired a cruise missile at Riyadh;
   Saudi defences intercepted it. The Saudi-led coalition says it destroyed
   three Houthi ballistic missiles aimed at southern Saudi Arabia and carried
   out airstrikes in Yemen.

5. ISRAEL — UNITY TALKS: Caretaker PM Benjamin Netanyahu offered opposition
   leader Gadi Eisenkot the first turn as prime minister in a rotating unity
   government; talks are under way, with a 6 December deadline to form a
   government.

6. GAZA: Medecins Sans Frontieres suspends services at its Gaza City clinic
   today, after an Israeli strike killed two MSF staff outside the clinic on
   28 Nov (the Israeli army acknowledged the strike).

7. AUSTRALIA — VICTORIA: ABC projects a Coalition victory in Victoria's
   state election as counting continues, ending 12 years of Labor government.

8. FOOTER items: Honduras bus crash in Comayagua kills at least nine;
   Algeria's local elections — voting ends, counting starts; Beach Boys
   singer Mike Love dies at 85; magnitude 5 earthquake strikes California,
   no immediate injuries reported (USGS); nine Ukrainian children return home
   with Melania Trump's help.

NOT used (reporting dates 27-28 Nov, not 29 Nov): France recession, Black
Friday sales figures, the UK DWP cyberattack, the Nizhyn toll, the Russian
1,246-drone claim.

## Design plan — newspaper front page "THE WORLD TODAY"

Same proven shape as the 27/28 Nov entries (hand-rolled PNG writer + 5x7
bitmap font, stdlib-only, deterministic), but fresh content and fresh code.

- Masthead: THE WORLD TODAY / SUNDAY 29 NOVEMBER 2026 /
  ALL THE DAY'S NEWS ON ONE PAGE
- Lead story: Spain votes, with an illustration panel (ballot box + ballot
  paper, apartment buildings behind for the housing theme) and a figures box
  "350 SEATS - 176 FOR A MAJORITY"
- Two secondary columns:
  (a) Myanmar wedding strike (figures: 21 killed at the wedding, incl
      5 children; at least 30 in all);
  (b) China insists on reunification after Taiwan vote
- Bottom briefs row, four columns:
  - Houthi missile at Riyadh intercepted
  - Netanyahu offers Eisenkot first turn as PM
  - MSF suspends Gaza clinic services
  - Victoria Coalition win projected
- Footer strip: Honduras bus crash 9 dead; Algeria counts votes; Mike Love
  dies at 85; California quake magnitude 5; nine Ukrainian children home
- Facts must be stated exactly as verified above (no invented numbers,
  no hype, polls stated as polls, no Spain winner — results are not in yet).
