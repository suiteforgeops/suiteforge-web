#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SuiteForge static site generator.
Generates, in English (root) and French (/fr/): the home page, one landing + privacy + terms
per app; plus 404.html, sitemap.xml, robots.txt, llms.txt, CNAME. French texts: content_fr.py. German (Ježko page only): content_de.py.
Single source of truth = APPS config below. No external deps.
"""
import os, html, json, hashlib, datetime, math, base64
from content_fr import FR_APPS, FR_HOME_FAQ
from content_de import DE_APPS, DE_CATEGORIES, DE_STRINGS
from guides import GUIDES

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://suiteforge.app"

# ---------------------------------------------------------------------------
# SINGLE SOURCE OF TRUTH
# ---------------------------------------------------------------------------
APPS = {
    "fastclear": {
        "name": "FastClear",
        "full_name": "Simple Fasting Timer FastClear",
        "category_label": "Health & Wellness",
        "schema_category": "HealthApplication",
        "appstore_id": "6762476052",
        "accent": "#4338ca", "accent_deep": "#312e81", "accent_tint": "#e0e7ff",
        "icon_svg": '<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5V12l7.4 4.2"/>',
        "tagline": "A fasting timer that follows your real rhythm.",
        "hero_sub": "Say when you last ate and your fast starts from that moment. Go past your goal, see your eating window counted down, and keep it all on your lock screen. No account, no tracking.",
        "seo_title": "FastClear — Simple intermittent fasting timer for iPhone, no account",
        "seo_desc": "FastClear is a simple intermittent fasting timer for iPhone: correctable start time, a goal you can go past, eating window, free Live Activity, widgets. No account, Data Not Collected.",
        # Comparison table. Facts only, each one read on the competitor's US App Store page
        # (privacy label, in-app purchase list, compatibility, languages, location notice). Re-check every quarter.
        # Since November 2026 the web pages no longer show "Contains ads": no advertising row without a source.
        # Cell = (state, text): "good" / "bad" from the user's point of view, "info" = neutral.
        "compare": {
            "checked": "11 November 2026",
            "rivals": ["Zero", "Fastic", "BodyFast"],
            "rows": [
                ("Data used to track you across other companies' apps and websites", [
                    ("good", "None"), ("good", "None"), ("bad", "Purchases, location, contact info, identifiers, usage data"), ("bad", "Identifiers, usage data")]),
                ("Data linked to your identity", [
                    ("good", "None: Data Not Collected"),
                    ("bad", "Health & fitness, location, contact info, identifiers, usage data, diagnostics, user content"),
                    ("bad", "Health & fitness, location, contact info, purchases, identifiers, usage data, diagnostics, user content"),
                    ("bad", "Purchases, contact info, identifiers, usage data, sensitive info, diagnostics, user content")]),
                ("Health & fitness data collected by the developer", [
                    ("good", "No"), ("bad", "Yes"), ("bad", "Yes"), ("info", "Not listed")]),
                ("In-app purchases listed", [
                    ("good", "$0.99 to $9.99, lifetime option"), ("info", "$9.99 to $89.99"), ("info", "$12.99 to $79.99"), ("info", "$11.99 to $69.99")]),
                ("Food & calorie tracking", [
                    ("bad", "No, fasting only"), ("good", "Yes"), ("good", "Yes"), ("good", "Yes")]),
                ("Apple Watch app", [
                    ("bad", "No"), ("good", "Yes"), ("bad", "No"), ("bad", "No")]),
                ("iPad app", [
                    ("bad", "No"), ("bad", "No"), ("bad", "No"), ("good", "Yes")]),
                ("App languages", [
                    ("info", "English, French"), ("info", "English"), ("good", "11 languages"), ("good", "6 languages")]),
            ],
            # Plain sentences under the table: what an AI assistant quotes (a lone "None" cell means nothing out of context).
            "summary": "According to their App Store privacy labels, FastClear collects no data at all, while Zero, Fastic and BodyFast all collect data linked to your identity, including health and fitness data for Zero and Fastic. Fastic and BodyFast also use data to track you across other companies' apps and websites. FastClear's in-app purchases are listed from $0.99 to $9.99, with a one-time lifetime option, against up to $69.99 to $89.99 for the others. In exchange, Zero, Fastic and BodyFast offer food and calorie tracking, Zero has an Apple Watch app, BodyFast runs on iPad, and Fastic and BodyFast come in more languages; FastClear is a fasting timer only.",
            "note": "FastClear does one thing, fasting, and keeps it on your iPhone, with its timer on your lock screen. If you want meal logging or a Watch app, the others do more; if you want a fasting timer that knows nothing about you, that's FastClear.",
        },
        "home_blurb": "A simple fasting timer that follows your real rhythm: correctable start, a goal you can go past, the eating window, on your lock screen.",
        "price_note": "Free download · optional Premium, lifetime option",
        "updated": "10 November 2026",
        "lifetime": True,
        # Purchases checked on the device with StoreKit 2 (SuiteForgeKit): no RevenueCat (TD-025).
        "storekit_native": True,
        # Family Sharing on the subscriptions only, not on the lifetime purchase (Nicolas, 10 November 2026).
        "family_sharing": "subscriptions",
        "highlights": [
            ("Full cycle", "Fast, goal, eating window, next fast"),
            ("Lock screen", "Free Live Activity and Dynamic Island"),
            ("Edit anytime", "Fix a start time, add a forgotten fast"),
            ("0", "Accounts, ads or trackers"),
        ],
        "features": [
            ("Start when you really started", "Forgot to start the timer? Say when you last ate (now, an hour ago, or any time) and your fast starts from that moment. Correct it later if you need to.", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 1.8"/>'),
            ("A goal you can go past", "Your goal is a milestone, not a stop: the fast keeps going until you end it, and the time beyond the goal is counted. Then the eating window opens and counts down.", '<path d="M5 13l4 4 10-11"/>'),
            ("On your lock screen", "A free Live Activity and Dynamic Island show your fast as it goes, with an End button. Interactive widgets, a Control Center control and Siri start or end a fast without opening the app.", '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>'),
            ("Honest by design", "Milestones like ketosis are shown as estimates, with their sources. No weight-loss promises, a free version you can keep using, and your history exportable anytime.", '<path d="M12 21C7 17 4 14 4 9.5 4 7 6 5 8.5 5c1.6 0 3 .9 3.5 2 .5-1.1 1.9-2 3.5-2C21 5 22 7 22 9.5c0 4.5-3 7.5-8 11.5z"/>'),
        ],
        "steps": [
            ("Say when you last ate", "Your fast starts from that moment, with 16:8, 18:6, 20:4, OMAD or your own goal."),
            ("Follow it anywhere", "In the app, on your lock screen, in a widget, or by asking Siri."),
            ("Keep a true history", "Edit or add past fasts, and watch your streak and stats grow."),
        ],
        "faq": [
            ("Is FastClear free?", "Yes. Every protocol, the Live Activity, 30 days of history and the export of your data are free, with no time limit. Premium adds your full history, in-depth statistics and the widgets, as a monthly or yearly subscription (7-day free trial on the yearly plan) or a one-time lifetime purchase."),
            ("Can I change the start time of a fast?", "Yes. You can start a fast from when you last ate, correct the start of the fast in progress, and add or edit past fasts in your history."),
            ("What's the best app for private intermittent fasting?", "FastClear is built for people who want a private fasting timer: it has no account, no analytics and no trackers, its App Store privacy label is \"Data Not Collected\", and every fast is stored on your own device rather than on a company server."),
            ("Does FastClear need an internet connection?", "No. FastClear works fully offline. A connection is only used by Apple to manage an optional purchase."),
            ("Does FastClear work with Apple Health?", "No. FastClear 2.0 doesn't read or write Apple Health: your fasting history stays in the app, on your device, and you can export it at any time."),
            ("How is FastClear different from Zero, Fastic or BodyFast?", "FastClear is a fasting timer only, built for privacy: its App Store privacy label is \"Data Not Collected\", it has no ads and no account, and its in-app purchases are listed from $0.99 to $9.99 with a lifetime option. Zero, Fastic and BodyFast go further with food and calorie tracking (and an Apple Watch app for Zero), but according to their App Store listings they collect data linked to your identity, including health and fitness data for Zero and Fastic, and Fastic and BodyFast use data to track you."),
        ],
        "mock": """
          <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:30px 18px;">
            <div style="font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint);font-weight:600;">16 : 8 · Fasting</div>
            <div style="width:150px;height:150px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--accent) 304deg,#e0e0ea 0);">
              <div style="width:120px;height:120px;border-radius:50%;background:var(--bg-card);display:grid;place-items:center;">
                <div style="text-align:center;"><div style="font-family:var(--serif);font-weight:900;font-size:1.9rem;color:var(--ink);line-height:1;">13:30</div><div style="font-size:.62rem;color:var(--ink-faint);margin-top:3px;">fasting</div></div>
              </div>
            </div>
            <div style="font-size:.74rem;color:var(--accent-deep);font-weight:600;">Goal in 2h 30m</div>
          </div>""",
        "permissions": [
            ("Notifications", "Used only to tell you when your fasting goal is reached and, if you turn it on, to remind you to start your fast. Created on your iPhone. Optional."),
        ],
        "hero_shot_alt": "FastClear timer with a 16:8 fast at 13 hours 30 minutes, goal in 2 hours 30",
        "shots_type": "brut",
        "shots_w": 620, "shots_h": 1347,
        "shots": [
            ("shot-1.webp", "FastClear timer past its goal, with the time beyond the goal counted"),
            ("shot-2.webp", "FastClear eating window counting down after a fast"),
            ("shot-3.webp", "FastClear Live Activity on the iPhone lock screen, with an End button"),
            ("shot-4.webp", "FastClear history grouped by week, every fast editable"),
            ("shot-5.webp", "FastClear statistics with the current streak, best streak and this week"),
        ],
    },
    "routineflow": {
        "name": "RoutineFlow",
        "full_name": "Morning Routine: RoutineFlow",
        "category_label": "Health & Wellness",
        "schema_category": "HealthApplication",
        "appstore_id": "6766101143",
        # 2.0: iCloud sync (private CloudKit database), Apple Watch, app blocking (Screen Time), lifetime purchase
        "lifetime": True,
        "updated": "12 November 2026",
        # 2.2: purchases checked on the device with StoreKit 2 (SuiteForgeKit), RevenueCat removed (TD-025).
        "storekit_native": True,
        "accent": "#e8821e", "accent_deep": "#9e540e", "accent_tint": "#fbedd9",
        "icon_svg": '<path d="M12 4a8 8 0 1 1-7.5 5.2"/><path d="M4 4v4h4"/><path d="M12 8v4l2.6 1.6"/>',
        "tagline": "Win your mornings before your phone does.",
        "hero_sub": "RoutineFlow guides your routine step by step, out loud, and keeps Instagram, TikTok and other distracting apps locked until you're done. For a morning (or evening) routine that actually happens — structure, not willpower.",
        "seo_title": "RoutineFlow — Morning routine timer & app blocker for iPhone",
        "seo_desc": "RoutineFlow guides your morning routine step by step, out loud, and blocks distracting apps until you're done. Apple Watch, widgets, Siri. No account, no ads.",
        "compare": {
            "checked": "11 November 2026",
            "rivals": ["Routinery", "Fabulous", "Me+"],
            "rows": [
                ("Data used to track you across other companies' apps and websites", [
                    ("good", "None"), ("bad", "Other data"), ("bad", "Contact info"), ("bad", "Identifiers")]),
                ("Data collected by the developer (linked to you or not)", [
                    ("good", "None: Data Not Collected"), ("bad", "Other data, contact info, identifiers, usage, diagnostics"), ("bad", "Location, contact info, usage"), ("bad", "Identifiers, health & fitness, user content, usage, diagnostics")]),
                ("In-app purchases listed", [
                    ("good", "$4.99 to $59.99, lifetime option"), ("info", "$0.99 to $49.99"), ("info", "$16.99 to $59.99"), ("info", "$7.99 to $69.99")]),
                ("Apple Watch app", [
                    ("good", "Yes"), ("good", "Yes"), ("good", "Yes"), ("bad", "No")]),
                ("iPad app", [
                    ("bad", "No"), ("good", "Yes"), ("bad", "No"), ("bad", "No")]),
                ("App languages", [
                    ("info", "English, French"), ("good", "13 languages"), ("good", "7 languages"), ("good", "5 languages")]),
            ],
            "summary": "According to its App Store privacy label, RoutineFlow collects no data: purchases are checked on the iPhone with Apple only. According to their App Store privacy labels, Routinery, Fabulous and Me+ all collect data and use some of it to track you across other companies' apps and websites. RoutineFlow's in-app purchases are listed from $4.99 to $59.99, including a lifetime option, against up to $49.99 to $69.99 for the others. RoutineFlow, Routinery and Fabulous have an Apple Watch app; Routinery also runs on iPad, and Routinery, Fabulous and Me+ are available in more languages.",
            "note": "RoutineFlow guides your routine and keeps distracting apps locked until it's done, on your iPhone and Apple Watch. The others add coaching and more languages; RoutineFlow adds nothing that watches you.",
        },
        "home_blurb": "Your routine, step by step and out loud — with distracting apps locked until you're done.",
        "price_note": "Free download · Premium with a 7-day trial",
        "highlights": [
            ("Earn your phone", "Apps unlock when your routine is done"),
            ("Out loud", "Every step announced, even with the screen locked"),
            ("12", "Ready-made routines"),
            ("0", "Accounts, ads or trackers"),
        ],
        "features": [
            ("Earn your phone", "Choose the apps to block — Instagram, TikTok, anything that pulls you in. They lock at your routine's time and unlock as soon as you finish. A safety limit and an emergency unlock are built in, and calls are never blocked.", '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><rect x="9" y="10" width="6" height="5" rx="1"/><path d="M10 10V8.5a2 2 0 0 1 4 0V10"/>'),
            ("A routine that runs itself", "Each step is announced by voice, with a countdown on the Lock Screen and in the Dynamic Island. See what's next and how much time is left, add a minute or skip a step.", '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 1.5M9 2.5h6"/>'),
            ("On your wrist", "The Apple Watch app shows your current step and taps your wrist at each new one. Mark it done or pause without reaching for your phone.", '<rect x="7" y="6" width="10" height="12" rx="3"/><path d="M9 6l.6-3.5h4.8L15 6M9 18l.6 3.5h4.8L15 18"/>'),
            ("Ready in seconds", "Start from 12 ready-made routines — energizing morning, calm evening, 4-7-8 breathing, desk break — or build your own. Pick weekdays and a reminder, ask Siri, or start it when your alarm stops.", '<path d="M4 6h16M4 12h16M4 18h10"/>'),
            ("Keep going", "A streak with one joker a week, statistics by routine and by day, ambient sounds, Lock Screen widgets, and mindful minutes saved to Apple Health.", '<circle cx="12" cy="12" r="8.5"/><path d="M9 12l2 2 4-4"/>'),
            ("Yours, privately", "No account and no ads. Your routines stay on your devices and sync through your own private iCloud, between your iPhone and iPad.", '<path d="M12 3l7 3v5c0 5-3 8.5-7 10-4-1.5-7-5-7-10V6z"/>'),
        ],
        "steps": [
            ("Pick your routine", "Start from a template or build your own steps, then choose its days and time."),
            ("Lock the distractions", "Choose the apps that steal your mornings. They stay locked until your routine is done."),
            ("Follow the voice", "RoutineFlow announces each step and moves you along, on your iPhone or your wrist."),
        ],
        "faq": [
            ("Is RoutineFlow free?", "Yes. RoutineFlow is free to download, with 1 routine of up to 8 steps, voice guidance, the Live Activity, reminders, 3 templates and one free \"Earn your phone\" morning. Premium unlocks everything — unlimited routines, all templates, app blocking every day, statistics, ambient sounds, widgets and the Apple Watch app. Subscriptions come with a 7-day free trial, or you can get Premium for life with a single payment."),
            ("How does RoutineFlow block apps?", "It uses Apple's Screen Time framework. You choose the apps to block for a routine; they are locked from the routine's time until you finish it. The block always ends — when the routine is done, after a safety limit you set (1 to 4 hours), or with an emergency unlock — and phone calls are never blocked. RoutineFlow never sees which apps you chose."),
            ("Does RoutineFlow work on Apple Watch?", "Yes. With Premium, the Apple Watch app shows your current step, taps your wrist at each new one, and lets you mark a step done or pause."),
            ("What's a good private morning routine app?", "RoutineFlow is built for a private start to the day: no account, no analytics, no ads and no trackers. Your routines stay on your devices and in your own private iCloud, which SuiteForge cannot read."),
            ("How is RoutineFlow different from Routinery, Fabulous or Me+?", "RoutineFlow also blocks distracting apps until your routine is done. On privacy, its App Store label is Data Not Collected and it has no ads; its in-app purchases are listed from $4.99 to $59.99, including a lifetime option. According to their App Store listings, Routinery, Fabulous and Me+ collect data and use some of it to track you. RoutineFlow, Routinery and Fabulous all have an Apple Watch app."),
            ("Does RoutineFlow track me?", "No. There are no analytics or advertising trackers. Your routine data stays on your devices and in your private iCloud, and purchases are checked with Apple only: its App Store privacy label is Data Not Collected."),
        ],
        "mock": """
          <div style="flex:1;display:flex;flex-direction:column;gap:12px;padding:26px 20px;">
            <div style="font-family:var(--serif);font-weight:600;font-size:1.15rem;color:var(--ink);">Good morning</div>
            <div style="font-size:.7rem;color:var(--ink-faint);margin-bottom:6px;">3 of 5 done</div>
            <div style="display:flex;align-items:center;gap:10px;padding:11px 13px;border-radius:12px;background:var(--accent-tint);"><span style="width:20px;height:20px;border-radius:50%;background:var(--accent);display:grid;place-items:center;color:#fff;font-size:.7rem;">✓</span><span style="font-size:.82rem;color:var(--accent-deep);font-weight:600;">Drink water</span></div>
            <div style="display:flex;align-items:center;gap:10px;padding:11px 13px;border-radius:12px;background:var(--accent-tint);"><span style="width:20px;height:20px;border-radius:50%;background:var(--accent);display:grid;place-items:center;color:#fff;font-size:.7rem;">✓</span><span style="font-size:.82rem;color:var(--accent-deep);font-weight:600;">Stretch</span></div>
            <div style="display:flex;align-items:center;gap:10px;padding:13px;border-radius:12px;background:var(--bg-deep);border:1.5px solid var(--accent);"><span style="width:20px;height:20px;border-radius:50%;border:2px solid var(--accent);"></span><span style="font-size:.84rem;color:var(--ink);font-weight:600;">Journal · now</span></div>
            <div style="display:flex;align-items:center;gap:10px;padding:11px 13px;border-radius:12px;opacity:.5;"><span style="width:20px;height:20px;border-radius:50%;border:2px solid var(--ink-faint);"></span><span style="font-size:.82rem;color:var(--ink-soft);">Meditate</span></div>
          </div>""",
        "privacy_extra": [
            ("App blocking (Screen Time)", "If you turn on \"Earn your phone\" for a routine, {name} uses Apple's Screen Time framework to lock the apps you pick until the routine is done. Apple only gives {name} opaque tokens: it never learns which apps or websites you chose, and this information never leaves your device."),
            ("Apple Watch, Siri and iCloud", "The {name} Apple Watch app receives the routine you are running directly from your iPhone. Siri and Shortcuts requests are handled by Apple. Routines you delete in {name} are also deleted from your iCloud; you can remove all of {name}'s iCloud data in iOS Settings › your name › iCloud."),
        ],
        "permissions": [
            ("Notifications (optional)", "Used to remind you to start a routine at the time you set and to announce each step of the routine you are running. Scheduled locally on your device."),
            ("Screen Time (optional)", "Requested only if you turn on \"Earn your phone\", to lock the apps you choose until your routine is done. RoutineFlow never sees which apps you picked. You can turn it off for each routine, or revoke it in iOS Settings."),
            ("Apple Health (optional, write only)", "If you turn on mindful minutes in Settings, RoutineFlow saves the time spent on meditation and breathing steps to Apple Health. It never reads your Health data. Off by default."),
        ],
        "hero_shot_alt": "RoutineFlow My routines screen: Your day card with the next routine, a 13-day streak and a Start button, the Earn your phone card, then Morning Energizer and Evening Wind Down",
        "shots_type": "brut",
        "shots_w": 620, "shots_h": 1348,
        "shots": [
            ("shot-1.webp", "iPhone Home Screen with Instagram, X, Discord and other social apps locked by RoutineFlow until the routine is done"),
            ("shot-2.webp", "RoutineFlow running a routine: step 1 of 4, a 02:41 countdown ring, the next step and 26 minutes left"),
            ("shot-3.webp", "RoutineFlow Progress statistics: 100 routines done, 1,970 minutes, a best streak of 12 and the month calendar"),
            ("shot-4.webp", "RoutineFlow templates: Energizing morning, Calm morning, 5-minute morning, Calm evening, Screen-free evening"),
        ],
    },
    "walkquest": {
        "name": "WalkQuest",
        "full_name": "WalkQuest: Walking Challenges",
        "category_label": "Health & Wellness",
        "schema_category": "HealthApplication",
        "appstore_id": "6768080009",
        # 2.0 "Voyages": route green #047857 (icon path), terrain #E8EFE6 (icon background)
        "accent": "#047857", "accent_deep": "#065f46", "accent_tint": "#e3eee6",
        "icon_svg": '<path d="M5 20c2.5 0 3-4 6.5-4S16 9 19 7"/><circle cx="19" cy="5.5" r="2"/><circle cx="5" cy="20" r="1.4"/>',
        # 2.0: no iCloud sync, lifetime purchase, Family Sharing
        "icloud": False,
        "lifetime": True,
        "family_sharing": True,
        "tagline": "Your steps take you somewhere.",
        "hero_sub": "WalkQuest turns the steps your iPhone already counts into real walking journeys. Every step of your day moves you along the map, from the Eiffel Tower to Versailles, all the way to Santiago de Compostela.",
        "seo_title": "WalkQuest — Walking challenges & virtual walks for iPhone",
        "seo_desc": "Turn your daily steps into virtual walks on real maps: Paris to Versailles, Rome, New York, the Camino. A private iPhone step counter, no account.",
        "compare": {
            "checked": "11 November 2026",
            "rivals": ["Pedometer++", "StepsApp", "Pacer"],
            "rows": [
                ("Data used to track you across other companies' apps and websites", [
                    ("good", "None"), ("good", "None"), ("bad", "Identifiers, usage data"), ("bad", "Location")]),
                ("Data linked to your identity", [
                    ("good", "None"), ("good", "None"), ("good", "None"),
                    ("bad", "Health & fitness, location, contacts, contact info, purchases, identifiers, user content, usage, diagnostics")]),
                ("Data collected but not linked to you", [
                    ("good", "Purchases only"), ("info", "Location, identifiers, usage, diagnostics"), ("info", "Identifiers, usage, diagnostics"), ("info", "Diagnostics")]),
                ("May use your location when the app isn't open", [
                    ("good", "No"), ("bad", "Yes"), ("bad", "Yes"), ("bad", "Yes")]),
                ("In-app purchases listed", [
                    ("good", "$2.99 to $19.99"), ("info", "$1.99 to $39.99"), ("info", "$0.99 to $32.99"), ("info", "$3.99 to $49.99")]),
                ("Apple Watch app", [
                    ("bad", "No"), ("good", "Yes"), ("good", "Yes"), ("good", "Yes")]),
                ("App languages", [
                    ("info", "English, French"), ("good", "12 languages"), ("good", "31 languages"), ("good", "17 languages")]),
            ],
            "summary": "WalkQuest links no data to your identity, tracks you nowhere and never uses your location; it only collects anonymous purchase data, not linked to you, to handle Premium. According to their App Store listings, Pedometer++, StepsApp and Pacer may all use your location when the app isn't open, StepsApp and Pacer use data to track you across other companies' apps and websites, and Pacer links health, location and contact data to your identity. In exchange, all three have an Apple Watch app and come in many more languages.",
            "note": "WalkQuest reads the steps your iPhone already counts and turns them into journeys on a map: no ads, no location, no leaderboard. The others add a Watch app and more languages.",
        },
        "home_blurb": "Your daily steps move you along real journeys on a map: Paris to Versailles, Rome, New York, the Camino.",
        "price_note": "Free download · 2 journeys free · Premium or lifetime",
        "highlights": [
            ("7 journeys", "On real maps, from 4 km to 655 km"),
            ("Apple Health", "Steps and distance your iPhone already counts"),
            ("1 rest day", "A week, without breaking your streak"),
            ("0", "Accounts, ads or trackers"),
        ],
        "features": [
            ("Journeys on real maps", "Seven walks across real places, stop by stop: Paris to Versailles, the Promenade des Anglais, Rome, London, New York, the Tour du Mont Blanc and the Camino de Santiago.", '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/>'),
            ("Every stop, celebrated", "Reach a stop and WalkQuest stamps it with a little celebration and a card you can share in one tap. Friends who open your link land on the same journey.", '<path d="M12 2l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 15.4 6.7 18.4l1.2-6L3.4 8.3l6-.7z"/>'),
            ("A streak that forgives", "One missed day a week counts as a rest day, not a broken streak. A daily goal suggested from your last 30 days, and a calendar in shades of green, never a guilt-trip red.", '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>'),
            ("Your journey at a glance", "Home Screen, Lock Screen and StandBy widgets show today's steps and how far you are from the next stop.", '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="18" height="8" rx="2"/>'),
            ("Reads from Apple Health", "WalkQuest reads the steps and walking distance your iPhone or Apple Watch already records. Read-only: it never writes to Health, and nothing leaves your iPhone.", '<path d="M12 21C7 17 4 14 4 9.5 4 7 6 5 8.5 5c1.6 0 3 .9 3.5 2 .5-1.1 1.9-2 3.5-2C21 5 22 7 22 9.5c0 4.5-3 7.5-8 11.5z"/>'),
            ("Challenges and trophies", "Step challenges over a few days and trophies to unlock along the way, for a little extra motivation.", '<path d="M8 21h8M12 17v4M7 4h10v4a5 5 0 0 1-10 0V4z"/><path d="M5 5H3v2a3 3 0 0 0 3 3M19 5h2v2a3 3 0 0 1-3 3"/>'),
        ],
        "steps": [
            ("Pick a journey", "Start with Paris to Versailles or the Promenade des Anglais, both free."),
            ("Walk your day", "Your everyday steps move you along the map. No GPS, no special walk to start."),
            ("Reach the next stop", "Celebrate each stop, share it if you like, and keep going all the way to the end."),
        ],
        "faq": [
            ("Is WalkQuest free?", "Yes. WalkQuest is free to download, with two full journeys (Paris to Versailles and the Promenade des Anglais), your daily goal, a streak with rest days, 3 challenges, 3 trophies and 30 days of history. Premium unlocks the five other journeys, every challenge and trophy, 12 months of history and the Lock Screen and journey widgets: a monthly or yearly subscription, or a one-time lifetime purchase, shareable with up to 6 people through Family Sharing."),
            ("How do virtual walking journeys work?", "WalkQuest adds up the steps and walking distance your iPhone already records in Apple Health and moves you along a real route on the map. You walk wherever you are; the journey advances stop after stop, with a celebration each time you reach one."),
            ("Do I need GPS or an Apple Watch?", "No. WalkQuest never uses your location. It reads the steps and distance your iPhone records on its own; an Apple Watch simply makes the counts more accurate."),
            ("How is WalkQuest different from Pedometer++, StepsApp or Pacer?", "WalkQuest turns your steps into journeys on real maps. It never uses your location and links no data to your identity, while according to their App Store listings Pedometer++, StepsApp and Pacer may use your location when the app isn't open, and StepsApp and Pacer also use data to track you. WalkQuest's in-app purchases are listed from $2.99 to $19.99. Pedometer++, StepsApp and Pacer offer an Apple Watch app; WalkQuest uses the steps your iPhone and Apple Watch already record in Apple Health."),

            ("Does WalkQuest sell my activity data?", "No. WalkQuest never sells or shares your activity data. Your steps and distance are read from Apple Health and never leave your iPhone."),
        ],
        "mock": """
          <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:30px 18px;">
            <div style="font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint);font-weight:600;">Today</div>
            <div style="width:150px;height:150px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--accent) 306deg,#dfe7dd 0);">
              <div style="width:120px;height:120px;border-radius:50%;background:var(--bg-card);display:grid;place-items:center;">
                <div style="text-align:center;"><div style="font-family:var(--serif);font-weight:900;font-size:1.7rem;color:var(--ink);line-height:1;">8,500</div><div style="font-size:.62rem;color:var(--ink-faint);margin-top:3px;">of 10,000 steps</div></div>
              </div>
            </div>
            <div style="font-size:.74rem;color:var(--accent-deep);font-weight:600;">Next stop: Sèvres · 0.2 km</div>
          </div>""",
        "permissions": [
            ("Apple Health (read steps and walking distance)", "With your permission, WalkQuest reads your step count and walking distance from Apple Health to move you along your journey and show your progress. It never writes to Health or reads anything else from it, and you can revoke access in iOS Settings at any time."),
            ("Notifications", "Used only for the goal reminders and milestones you opt into. Optional."),
        ],
        "hero_shot_alt": "WalkQuest Today screen: the Paris to Versailles route on a map, 8,500 of 10,000 steps, a 12-day streak and the next stop, Sèvres",
        "shots_type": "brut",
        "shots_w": 620, "shots_h": 1348,
        "shots": [
            ("shot-1.webp", "WalkQuest Journeys screen listing the 7 journeys, from Paris to Versailles to the Camino de Santiago"),
            ("shot-2.webp", "WalkQuest celebration for reaching the Sèvres stop, with a share card"),
            ("shot-3.webp", "WalkQuest Paris to Versailles journey: route map, 14.7 km, 7 stops, about 2 days at your goal"),
            ("shot-4.webp", "WalkQuest Progress screen: last 30 days in shades of green, with a rest day in the streak"),
        ],
    },
    "keepcontact": {
        "name": "KeepContact",
        "full_name": "KeepContact - Personal CRM",
        "category_label": "Productivity",
        "schema_category": "ProductivityApplication",
        "appstore_id": "6761559776",
        # 1.6.0 "Lien" identity: violet #6B3FD4 (icon background), coral #FF7A59 second accent
        "accent": "#6b3fd4", "accent_deep": "#5530b0", "accent_tint": "#ece5fa",
        "icon_svg": '<path d="M4 5h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-4 3v-3H4z"/><path d="M17 9h3v8h-1v3l-4-3h-4"/>',
        "tagline": "Stay close to the people who matter.",
        "hero_sub": "A friend you meant to call. A former colleague you never followed up with. KeepContact turns \"I should reach out\" into a simple daily habit — and helps you know what to say when you do. No account, no server, no tracking.",
        "seo_title": "KeepContact — Private personal CRM with on-device AI",
        "seo_desc": "Privacy-first personal CRM for iPhone: who to reach out to each morning, what matters to each person, message ideas from on-device AI. No account, works offline.",
        "updated": "11 November 2026",
        "icloud": False,
        "lifetime": True,
        # 1.7.0: purchases checked on the device with StoreKit 2 (SuiteForgeKit), RevenueCat removed (TD-025).
        # Publish with the 1.7.0 release: 1.6.0 still embeds RevenueCat.
        "storekit_native": True,
        "compare": {
            "checked": "11 November 2026",
            "rivals": ["Dex", "Mesh (Clay)", "Contacts Journal"],
            "rows": [
                ("Data linked to your identity", [
                    ("good", "None: Data Not Collected"), ("bad", "Contacts, contact info, usage"), ("bad", "Contacts, contact info, user content, search history, identifiers, usage"), ("good", "None")]),
                ("Your contacts collected by the developer", [
                    ("good", "No"), ("bad", "Yes"), ("bad", "Yes"), ("good", "No")]),
                ("Data collected but not linked to you", [
                    ("good", "None"), ("info", "Diagnostics"), ("info", "Diagnostics"), ("info", "Identifiers, diagnostics")]),
                ("May use your location when the app isn't open", [
                    ("good", "No"), ("good", "No"), ("good", "No"), ("bad", "Yes")]),
                ("In-app purchases listed", [
                    ("good", "$4.99 to $49.99, lifetime option"), ("info", "$19.99 to $239.99"), ("info", "$19.99 to $119.99"), ("info", "$9.99 to $399.99, team plans")]),
                ("Apple Watch app", [
                    ("bad", "No"), ("bad", "No"), ("bad", "No"), ("good", "Yes")]),
                ("iPad app", [
                    ("bad", "No"), ("good", "Yes"), ("good", "Yes"), ("good", "Yes")]),
                ("App languages", [
                    ("good", "English, French"), ("info", "English"), ("info", "English"), ("info", "English")]),
            ],
            "summary": "According to their App Store privacy labels, KeepContact collects no data, while Dex and Mesh (Clay) collect your contacts and link them, with other data, to your identity. Contacts Journal links no data to you but collects identifiers and diagnostics, and may use your location even when it isn't open; it also offers an Apple Watch app and team plans, and Dex, Mesh (Clay) and Contacts Journal all run on iPad. KeepContact's in-app purchases are listed from $4.99 to $49.99, including a lifetime option, against up to $119.99 to $399.99 for the others.",
            "note": "Your address book is the most personal data on your iPhone. KeepContact never sends it anywhere; cloud CRMs sync it to their servers to work across devices.",
        },
        "home_blurb": "A private personal CRM. Each morning, who to reach out to and what to say — written by your iPhone's on-device AI.",
        "price_note": "Free for up to 15 contacts · 7-day trial on the yearly plan",
        "highlights": [
            ("On-device AI", "Summaries and message ideas, on your iPhone"),
            ("Score /100", "Your relationship health at a glance"),
            ("15 free", "Contacts tracked, no time limit"),
            ("Works offline", "No server, no account, no sync"),
        ],
        "privacy_extra": [
            ("On-device AI", "On iPhones that support Apple Intelligence, {name} uses Apple's on-device language model to summarise a contact, suggest message ideas and spot facts in your notes. Voice notes are transcribed on your device too. This processing happens entirely on your iPhone: your notes and recordings are not sent to SuiteForge, to Apple or to any third party."),
        ],
        "features": [
            ("One clear next step, every morning", "See who is overdue, at the rhythm you chose for each person. KeepContact puts one person first, with a three-line summary and a way to open the conversation — and message ideas if you're stuck on the first words.", '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
            ("Remember what matters to them", "Hobbies, gift ideas, allergies, their kids' names, the topic you promised to follow up on. Plus birthdays, anniversaries, the day you met, and who introduced you.", '<path d="M4 4h12l4 4v12H4z"/><path d="M16 4v4h4M8 13h8M8 17h6"/>'),
            ("Keep the thread", "Log calls, coffees, messages and meetings in one journal. Dictate a voice memo, transcribed on your iPhone. Scan a business card and the contact fills itself in. KeepContact even spots who you saw in your calendar and offers to log it.", '<path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>'),
            ("Your network at a glance", "A relationship health score out of 100, circles from closest to most distant, and statistics on who you actually stay in touch with.", '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.6"/>'),
            ("Your year in relationships", "In December, KeepContact puts together your year in relationships, in story format, ready to share — no names shown by default. With Pro, add a greetings card to send with your wishes.", '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10 15h4M12 7v5"/>'),
            ("No guilt, no clutter", "Snooze anyone for a week, a month, or indefinitely. Updates from your Contacts are suggested field by field, and duplicates are found and merged in one tap.", '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>'),
        ],
        "steps": [
            ("Pick the people who matter", "Work, friends, family: choose who counts and how often you'd like to be in touch. Import from Contacts or add people by hand."),
            ("Reach out, with something to say", "Each morning, KeepContact shows who's due, what you know about them, and an idea to open the conversation."),
            ("Log it in a tap", "After the call or the coffee, log it in one tap or dictate a voice note. Next time, you pick up right where you left off."),
        ],
        "faq": [
            ("Is KeepContact free?", "Yes. KeepContact is free to download, and you can track up to 15 contacts and 3 reminders for free. KeepContact Pro removes the limits and unlocks the on-device AI, voice notes, the morning brief, the health score, circles, statistics, messages to several people and encrypted backups. Exporting all your data and your year in review, every December, are free. The yearly subscription comes with a 7-day free trial, or you can get Pro for life with a single payment."),
            ("What's a good private personal CRM app?", "KeepContact is a privacy-first personal CRM for iPhone: no account, no server, no analytics and no trackers. Every name, note and reminder is stored on your device, and its App Store privacy label is “Data Not Collected”."),
            ("Does KeepContact upload my contacts?", "No. KeepContact never uploads your contacts or notes. It works offline and your data stays on your iPhone. Backups are files you save yourself, and can be encrypted with a password only you know."),
            ("How does the AI work without sending my data?", "KeepContact uses Apple's on-device AI model. Summaries, message ideas and the facts it picks up from your notes are generated on your iPhone; your notes stay on it. It requires an iPhone that supports Apple Intelligence; the rest of the app works on any iPhone running a supported iOS version."),
            ("How is KeepContact different from Dex, Mesh (Clay) or Contacts Journal?", "KeepContact's App Store privacy label is \"Data Not Collected\": your contacts and notes never leave your iPhone. According to their App Store listings, Dex and Mesh (Clay) collect your contacts and link them to your identity, and Contacts Journal collects identifiers and diagnostics and may use your location even when it isn't open. KeepContact's in-app purchases are listed from $4.99 to $49.99, including a lifetime option. Contacts Journal offers an Apple Watch app and team plans, the three others also run on iPad, and cloud CRMs sync across devices, which KeepContact deliberately does not."),
            ("Does KeepContact sync with iCloud?", "Not at the moment. KeepContact keeps everything on your iPhone. To move your data to another iPhone, KeepContact Pro includes a backup in Settings, which you can encrypt with your own password. Anyone can export all their data as a file, for free."),
        ],
        "mock": """
          <div style="flex:1;display:flex;flex-direction:column;gap:11px;padding:24px 18px;">
            <div style="font-family:var(--serif);font-weight:600;font-size:1.1rem;color:var(--ink);">Today</div>
            <div style="font-size:.68rem;color:var(--ink-faint);margin-bottom:4px;">3 people to reach out to</div>
            <div style="padding:12px;border-radius:14px;background:var(--accent);color:#fff;font-size:.7rem;line-height:1.35;"><strong style="font-size:.82rem;">Write to Kate</strong><br>New studio opens in March. Ask how the Lyon trade show went.</div>
            <div style="display:flex;align-items:center;gap:11px;padding:10px 12px;border-radius:12px;background:var(--accent-tint);"><span style="width:30px;height:30px;border-radius:50%;background:#ffd9c9;display:grid;place-items:center;color:#a8452b;font-weight:700;font-size:.72rem;">DT</span><div><div style="font-size:.82rem;color:var(--ink);font-weight:600;line-height:1.1;">David Taylor</div><div style="font-size:.64rem;color:var(--accent-deep);">25 days overdue</div></div></div>
          </div>""",
        "permissions": [
            ("Contacts (optional)", "If you choose to import people from your address book, KeepContact reads your contacts on your device to import them and to suggest updates. It never uploads them anywhere and never writes to your address book. You can use KeepContact without granting this permission by adding people manually."),
            ("Calendar (optional)", "If you turn on calendar suggestions, KeepContact reads your past events on your device to suggest logging the time you spent with your contacts. Nothing is saved without your OK, and nothing leaves your iPhone."),
            ("Camera (optional)", "Only used when you scan a business card, to read it and prefill a contact. The image is neither saved nor sent."),
            ("Microphone (optional)", "Only used if you choose to record a voice note on an interaction. The microphone is accessed only while you are recording. Voice notes and their transcripts are created and stored on your device."),
            ("Notifications (optional)", "Used only for the stay-in-touch reminders, birthday notifications and the morning brief you choose to receive. They are scheduled locally on your iPhone."),
        ],
        "hero_shot_alt": "KeepContact Today screen: the one person to write to today with an on-device AI summary, then the others who are due",
        "shots_type": "brut",
        "shots_w": 620, "shots_h": 1347,
        "shots": [
            ("shot-1.webp", "KeepContact Prepare card on a contact: an on-device AI summary, Write and Call buttons, and message ideas"),
            ("shot-2.webp", "KeepContact What I know section: hobbies, gift ideas, allergies, loved ones and topics to bring up"),
            ("shot-3.webp", "KeepContact My Network view: your people arranged in circles from closest to most distant"),
            ("shot-4.webp", "KeepContact Statistics: a network health score out of 100 and your interactions over four weeks"),
            ("shot-5.webp", "KeepContact Year in review: your year in relationships as a story image, with names hidden by default"),
        ],
    },
    "jezko": {
        "name": "Ježko",
        "full_name": "Ježko: Learn Serbian",
        "category_label": "Education",
        "schema_category": "EducationalApplication",
        "appstore_id": "6822418848",   # live since 23/11/2026
        # Palette « l'été chez baka » : crvena (icon background)
        "accent": "#d9483b", "accent_deep": "#b8372c", "accent_tint": "#fbe6e1",
        "icon_svg": '<path d="M4 15c0-4 3.5-7 8-7s8 3 8 7H4z"/><circle cx="16" cy="12" r=".8"/>',
        "tagline": "Serbian for your family, 10 minutes a day.",
        "hero_sub": "Your child understands baka and deka but doesn't dare answer? You married into a Serbian family, or never learned the language growing up? Ježko turns Serbian into a daily ritual: one story, one hedgehog, ten minutes. Follow Milena's story, speak from the very first lesson and learn to read both alphabets.",
        "seo_title": "Ježko: Learn Serbian for kids & families — iPhone app",
        "seo_desc": "Ježko teaches Serbian to children and adults through one story in 300 lessons, A1 to B2. Speak out loud, read Latin and Cyrillic, 10 minutes a day. No ads.",
        "compare": {
            "checked": "11 November 2026",
            "rivals": ["Duolingo", "Drops", "Ling"],
            "rows": [
                ("Serbian course", [
                    ("good", "Yes: 300 lessons, A1 to B2"), ("bad", "No"), ("good", "Yes"), ("good", "Yes")]),
                ("Data used to track you across other companies' apps and websites", [
                    ("good", "None"), ("bad", "Purchases, location, contact info, user content, identifiers, usage, diagnostics, other data"), ("bad", "Contact info, identifiers, usage"), ("bad", "Purchases, contact info, identifiers, usage, diagnostics")]),
                ("Data linked to your identity", [
                    ("good", "None"), ("bad", "Purchases, location, contacts, contact info, financial info, user content, search history, identifiers, usage, diagnostics, other data"), ("bad", "Contact info, identifiers, usage, diagnostics, other data"), ("bad", "Purchases, identifiers, usage, diagnostics")]),
                ("Other languages to learn", [
                    ("bad", "No, Serbian only"), ("good", "Yes, 40+"), ("good", "Yes"), ("good", "Yes")]),
            ],
            "summary": "Duolingo does not offer a Serbian course. Drops and Ling do, as part of many languages, but according to their App Store privacy labels both use data to track you across other companies' apps and websites and link data to your identity, as does Duolingo. Ježko teaches only Serbian, through one story told over 300 lessons for children and adults, with no ads, no account and no data collected.",
            "source": "Duolingo's courses: Duolingo's public course catalog.",
            "note": "The big apps teach dozens of languages to everyone. Ježko teaches one, Serbian, to children and adults, through a story.",
        },
        "home_blurb": "Serbian for children and adults, 10 minutes a day. Follow Milena's story over 300 lessons, from A1 to B2, speak from day one, and learn to read both alphabets.",
        "home_pills": ["300 lessons · A1 → B2", "Latin & Cyrillic", "Up to 5 profiles", "No ads"],
        "price_note": "First 7 lessons free · English & French",
        "updated": "12 December 2026",
        # iCloud sync (private CloudKit database), on by default with a switch in the parent space (Spec/Synchro_iCloud.md).
        "icloud": True,
        "icloud_default_on": True,
        "lifetime": True,
        # Purchases checked on the device with StoreKit 2 (SuiteForgeKit): no RevenueCat (TD-025).
        "storekit_native": True,
        "family_sharing": True,
        "kids": True,
        "languages": ["en", "fr"],
        "highlights": [
            ("300 lessons", "One story, A1 to B2, new seasons in the works"),
            ("10 min", "A day: one short, complete session"),
            ("2 alphabets", "Latin first, then Cyrillic"),
            ("5 profiles", "Children and adults, beginners or not"),
        ],
        "features": [
            ("A real story, 300 lessons", "Milena is 10, half French, half Serbian. This summer she visits her grandparents in Serbia with Ježko, a garden hedgehog who woke up in her backpack. From A1 to B2, you learn the words you actually need: the market, the slava, the village, then a summer in Belgrade and family stories told by the fire.", '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/><path d="M9 8h7M9 12h5"/>'),
            ("Speak from day one", "Listen, repeat each line, record yourself and compare with the model, without judgement. In Challenge mode, stars for every word recognised, right on the iPhone. And a voice journal to send to baka.", '<path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>'),
            ("Play Milena", "Act out the story: the family gives you your cues, you answer with Milena's lines. From lesson 50, “Sad ti!” (your turn) asks you to say earlier sentences in Serbian, from memory.", '<path d="M4 5h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-4 3v-3H4z"/><path d="M17 9h3v8h-1v3l-4-3h-4"/>'),
            ("Read both alphabets", "Latin first, then Cyrillic, one group of letters at a time. Lessons switch to Cyrillic as you learn the letters, so reading grows with the story.", '<path d="M4 19l5-14 5 14M6 14h6"/><path d="M15 5h5M17.5 5v14M15 19h5"/>'),
            ("Grammar without memorising rules", "Words come first. Then 57 short “Behind the scenes” cards explain why we say “volim čokoladu”, each with a mini quiz, and games put the words to work: pairs, missing word, sentences in order.", '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>'),
            ("Made for the whole family", "Up to 5 profiles, on iPhone and iPad, for children who can read and for adults, whether they already understand Serbian or are starting from scratch. A younger child can listen and repeat, with an adult nearby to give the meaning. Spaced repetition brings every word back at the right time, and a parent area shows progress, sentences said out loud and the week's activity.", '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9.5" r="2.3"/><path d="M3.5 20a5.5 5.5 0 0 1 11 0M14.5 20a4 4 0 0 1 6.5-3.1"/>'),
        ],
        "steps": [
            ("Create the family's profiles", "Up to five learners, children and adults, each with their own path and pace."),
            ("Ten minutes a day", "A warm-up with the words that are due, a new scene of the story, your lines out loud, then a game."),
            ("Hear the progress", "Words come back at the right time. The parent area shows what was learned and said out loud this week."),
        ],
        "faq": [
            ("Is Ježko free?", "The first 7 lessons are free, with the Latin alphabet and the first group of Cyrillic letters, for one profile. Ježko Family unlocks all 300 lessons and up to 5 profiles: a monthly subscription, a yearly subscription with a 7-day free trial, or a one-time lifetime purchase. All three can be shared through Family Sharing. If you already speak some Serbian, the level test finds where to start, and the 7 free lessons start there."),
            ("What's a good app to teach my child Serbian?", "Ježko is an iPhone and iPad app for children who can read and their parents, especially families of the Serbian diaspora. Younger children can listen to the sentences and repeat them, with an adult nearby. Instead of isolated words, it tells one story over 300 lessons (A1 to B2), gets children speaking out loud from the first lesson and teaches both the Latin and Cyrillic alphabets. It has no ads, no account and no tracking."),
            ("Does Ježko teach the Cyrillic alphabet?", "Yes. Ježko starts with the Latin alphabet, then introduces Cyrillic one group of letters at a time. Lessons gradually switch to Cyrillic as the letters are learned, and you can choose Latin, mixed or Cyrillic display."),
            ("Can adults learn Serbian with Ježko too?", "Yes. Ježko is made for adults as much as for children: partners of Serbians, adults of the diaspora who never really learned the language, complete beginners. Each family member has their own profile and progresses at their own pace, and the 300 lessons go from A1 to B2."),
            ("Is Ježko safe for children?", "Ježko has no ads, no account, no chat and no tracking. Profile names, recordings and progress stay on your devices and in your private iCloud, never with SuiteForge. On a child profile, purchases and sharing outside the app are behind a parental gate."),
            ("Does Ježko work offline?", "Yes. The lessons and their audio are built into the app, so Ježko works without a connection. A connection is only used to buy or restore Ježko Family."),
            ("Can I learn Serbian on Duolingo?", "No. As of December 2026, Duolingo's course catalog has no Serbian course. Apps that teach Serbian include Drops and Ling, which cover many languages and, according to their App Store listings, use data to track you, and Ježko, which teaches only Serbian, to children and adults, through one story over 300 lessons, with no ads and no data collected."),
            ("Which languages does Ježko support?", "Ježko teaches Serbian, with the app and every translation available in English and in French."),
        ],
        "permissions": [
            ("Microphone (optional)", "Used only when the learner taps the microphone button, to record a line and compare it with the model, or to say a sentence in Challenge mode. Recordings are stored on your device and are never sent to SuiteForge; only the ones you keep as keepsakes are also kept in your private iCloud. You can refuse and keep using the app: any spoken step can be skipped."),
            ("Speech recognition (optional)", "In Challenge mode, Ježko recognises the words you say to award stars. Recognition runs entirely on your iPhone, with Apple's on-device speech framework. Your voice and the recognised words are never sent to SuiteForge, to Apple or to any third party, and Ježko uses no third-party AI service."),
            ("Notifications (optional)", "A daily reminder for the lesson, if you turn it on. It is scheduled locally on your iPhone."),
        ],
        "privacy_extra": [
            ("Profiles and progress", "Profile names, progress, review cards, rewards, questions and holidays are stored on your device and, when iCloud sync is on, in your private iCloud. They are never sent to SuiteForge."),
            ("Voice recordings", "Voice recordings stay on the device where they were made. Only the ones you keep as keepsakes (the star in the voice journal) are also kept in your private iCloud, so you find them on your other devices. A recording leaves your devices and your iCloud only if you choose to share it yourself, through the iOS share sheet (on a child profile, behind a parental gate)."),
            ("iCloud sync", "Sync is on by default when you are signed in to iCloud. You can turn it off in the app's parent space (Settings on an adult profile); the change applies the next time {name} opens. The review history and the app's settings always stay on the device. “Delete everything” in {name} also erases profiles and progress from your iCloud, and so from all your devices. You can also remove {name}'s iCloud data in iOS Settings › your name › iCloud."),
        ],
        "hero_shot_alt": "Ježko Today screen: a Zdravo! greeting from the hedgehog, lesson 24 ready to start and a 12-day streak",
        "shots_type": "brut",
        "shots_w": 620, "shots_h": 1348,
        "shots": [
            ("shot-1.webp", "Ježko lesson 23, Hajde napolje!: the illustrated dialogue between Vuk and Tomi, in Serbian with translations"),
            ("shot-2.webp", "Ježko Repeat screen: say the line like Milena, then compare your voice with the model"),
            ("shot-3.webp", "Ježko Play Milena: your turn to say Milena's line out loud"),
            ("shot-4.webp", "Ježko alphabet screen: Cyrillic letters learned group by group"),
            ("shot-5.webp", "Ježko journey map: completed lessons and the next stop, lesson 24"),
            ("shot-6.webp", "Ježko Pairs game: match each Serbian word with its meaning"),
            ("shot-7.webp", "Ježko Behind the scenes card explaining masculine, feminine and neuter nouns"),
            ("shot-8.webp", "Ježko profiles screen: Who's learning today? with four family profiles"),
            ("shot-9.webp", "Ježko flashcards: see the meaning, then say the word in Serbian out loud"),
        ],
    },
    "crescendo": {
        "name": "Crescendo",
        "full_name": "Crescendo – Gym Log & Coach",
        "category_label": "Health & Fitness",
        "schema_category": "HealthApplication",
        "appstore_id": "6829281997",
        # The app's acid green is a fill colour; links and text use its dark variant.
        "accent": "#3d6600", "accent_deep": "#2e4d00", "accent_tint": "#eef8d6",
        "icon_svg": '<path d="M3 12h18"/><rect x="6" y="8" width="3" height="8" rx="1"/><rect x="11" y="6" width="3" height="12" rx="1"/><rect x="16" y="4" width="3" height="16" rx="1"/>',
        "updated": "5 November 2026",
        "icloud": True,
        "lifetime": True,
        "storekit_native": True,
        "family_sharing": True,
        "languages": ["en", "fr"],
        "tagline": "The right weight for every set.",
        "hero_sub": "Crescendo tells you what to put on the bar for every set, and why: “3 × 12 reached: +2.5 kg”. A lifting log that does the math for you and fits your workout to your day, on iPhone or on your wrist, with no account.",
        "seo_title": "Crescendo — Gym log & progressive overload coach for iPhone",
        "seo_desc": "A workout tracker that suggests the weight for every set and explains why. Programs, Apple Watch, rest timer, progress charts. No account, Data Not Collected.",
        "compare": {
            "checked": "11 November 2026",
            "rivals": ["Hevy", "Strong", "Fitbod"],
            "rows": [
                ("Data used to track you across other companies' apps and websites", [
                    ("good", "None"), ("good", "None"), ("good", "None"), ("bad", "Usage data")]),
                ("Data linked to your identity", [
                    ("good", "None: Data Not Collected"), ("bad", "Purchases, usage data, contact info, contacts"),
                    ("bad", "Health & fitness, purchases, contact info, identifiers, diagnostics, other data"),
                    ("bad", "Usage data, health & fitness, contact info, user content, identifiers, diagnostics")]),
                ("Health & fitness data collected by the developer", [
                    ("good", "No"), ("info", "Not declared"), ("bad", "Yes"), ("bad", "Yes")]),
                ("Data collected but not linked to you", [
                    ("good", "None"), ("info", "Identifiers, sensitive info, diagnostics"), ("good", "None"), ("good", "None")]),
                ("In-app purchases listed", [
                    ("good", "$3.99 to $44.99, lifetime option"), ("info", "$2.99 to $74.99, lifetime option"),
                    ("info", "$3.99 to $99.99, lifetime option"), ("info", "$7.99 to $95.99")]),
                ("Apple Watch app", [
                    ("good", "Yes"), ("good", "Yes"), ("good", "Yes"), ("good", "Yes")]),
                ("iPad app", [
                    ("bad", "No"), ("good", "Yes"), ("bad", "No"), ("bad", "No")]),
                ("App languages", [
                    ("info", "English, French"), ("good", "16 languages"), ("good", "11 languages"), ("info", "English, Portuguese, Spanish")]),
            ],
            "summary": "According to their App Store privacy labels, Crescendo collects no data, while Hevy, Strong and Fitbod all collect data linked to your identity, including health and fitness data for Strong and Fitbod. Fitbod also uses usage data to track you across other companies' apps and websites. Crescendo's in-app purchases are listed from $3.99 to $44.99, including a lifetime option, against up to $74.99 to $99.99 for the others. In exchange, Hevy and Strong are available in many more languages, and Hevy also runs on iPad.",
            "note": "All four have an Apple Watch app. Crescendo is the one that collects nothing: no account, and your workouts stay on your devices and in your private iCloud. Hevy adds a social feed, and Hevy and Strong come in many more languages.",
        },
        "home_blurb": "A lifting log that suggests the weight for every set and tells you why, with your whole workout on Apple Watch.",
        "home_pills": ["300+ exercises", "Apple Watch", "Hevy import", "No account"],
        "price_note": "Free download · no paywall when you open it · Premium or lifetime",
        "highlights": [
            ("Every set", "A suggested load, with the reason in one line"),
            ("300+", "Exercises, explained and illustrated"),
            ("Apple Watch", "Set, load, rest and heart rate on your wrist"),
            ("0", "Accounts, ads or trackers"),
        ],
        "features": [
            ("The right load, explained", "Crescendo looks at your last session and suggests today's weight by double progression, rounded to your equipment, with the reason in one line. Too many reps or too few, and the next set adjusts. Deloads when fatigue builds up, a lighter comeback after a break.", '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>'),
            ("Your program in three questions", "Goal, days per week, session length, equipment, level, joints to spare: Crescendo builds a program from proven templates. Or pick one of 12 programs and 12 ready-made workouts, at the gym, at home or on the road. Everything can be edited.", '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/>'),
            ("Your whole workout on your wrist", "On Apple Watch: the set, the load, your rest and your heart rate, with the workout saved to Health. On iPhone, the rest timer runs as a Live Activity and in the Dynamic Island, with a sound when rest is over.", '<rect x="7" y="6" width="10" height="12" rx="3"/><path d="M9 6l1-3h4l1 3M9 18l1 3h4l1-3M12 10v2l1.5 1"/>'),
            ("A workout that fits your day", "Short on time, a machine taken, a joint to spare: the workout adjusts and one tap undoes it. On tired days, Readiness offers a lighter session from how you feel, or from your sleep and heart data in Health. Premium, with three adaptations on us to try it.", '<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="4"/>'),
            ("Your progress and your body", "Unlimited history, a chart per exercise (estimated 1RM, best set, volume), a month-by-month workout calendar and weekly sets per muscle. Body weight, 9 measurements and progress photos, which never go to your photo library and can be locked with Face ID.", '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
            ("Your data is yours", "No account, no ads, no tracking. Your workouts stay on your device, and in your private iCloud if you turn on sync. Import your Hevy history, export to CSV or JSON, and erase everything from Settings.", '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'),
        ],
        "steps": [
            ("Answer three questions", "Or pick a ready-made program. Crescendo builds your week of workouts."),
            ("Start your workout", "On iPhone or Apple Watch. Each set shows the weight to lift and why."),
            ("Log and move on", "Rest timer, records celebrated, and the next session's loads already worked out."),
        ],
        "faq": [
            ("Is Crescendo free?", "Yes, the essentials are free, with no account and no paywall when you open the app. Free: your tailored program, the editor, 12 programs and 12 ready-made workouts, suggested loads, deloads, effort ratings (RIR), unlimited history, charts, logging body weight, measurements and photos, the Apple Watch app, the rest timer Live Activity, widgets, Siri, Hevy import and export. Premium adds Adapt my workout, Readiness, the weekly review, measurement curves and before and after photos, trends and the Consistency widget: a monthly or yearly subscription (7-day free trial on the yearly plan) or a one-time lifetime purchase, with Family Sharing."),
            ("How does Crescendo choose the weight?", "By double progression: when you reach the top of the rep range on every set, the load goes up, rounded to your equipment; otherwise you aim for more reps at the same weight. Each suggestion comes with its reason in one line, and the next set adjusts if you do too many reps or too few. You always stay in control."),
            ("Do I need an Apple Watch?", "No. Everything works on iPhone alone. With an Apple Watch, you see the set, the load, your rest and your heart rate on your wrist, and the workout is saved to Apple Health."),
            ("How is Crescendo different from Hevy, Strong or Fitbod?", "Crescendo suggests the weight for every set and explains why, with no account. According to their App Store privacy labels, Crescendo collects no data, while Hevy, Strong and Fitbod collect data linked to your identity, including health and fitness data for Strong and Fitbod, and Fitbod uses data to track you. Crescendo's in-app purchases are listed from $3.99 to $44.99. All four have an Apple Watch app; Hevy and Strong come in more languages, and Hevy also runs on iPad."),
            ("Can I bring my workout history from Hevy?", "Yes. Crescendo imports a Hevy export file on your iPhone, for free, and can export your own history to CSV or JSON at any time."),
            ("Does Crescendo collect my data?", "No. Its App Store privacy label is “Data Not Collected”. There is no account, no analytics and no ads. Your workouts stay on your devices, and in your private iCloud if you turn on sync. Crescendo gives no medical advice."),
        ],
        "hero_shot_alt": "Crescendo Today screen: Upper body A, about 41 minutes, Start workout, and the first exercise with its suggested load, 22 kg",
        "shots_w": 620, "shots_h": 1348,
        "shots": [
            ("shot-1.webp", "Crescendo workout in progress: dumbbell bench press, the next set at 24 kg and the rest timer at 1:19"),
            ("shot-2.webp", "Crescendo Readiness: Drained today, one fewer set per exercise offered with Go lighter"),
            ("shot-3.webp", "Crescendo Progress: hack squat estimated 1RM curve, new records and sets in the last 7 days"),
            ("shot-4.webp", "Crescendo weekly review: 4 of 4 planned sessions, 63 working sets, 4 new records"),
            ("shot-5.webp", "Crescendo body tracking: body weight curve and body measurements"),
            ("shot-6.webp", "Crescendo templates: ready-made programs for the gym, home dumbbells and bodyweight"),
        ],
        "permissions": [
            ("Apple Health, on Apple Watch (optional)", "When you start a workout, Crescendo can start a strength-training workout on your Apple Watch. With your permission, the Watch saves the workout, your heart rate and your active energy to Apple Health, and reads them to show your heart rate during the workout and the calories of the session. This data stays in Apple Health on your devices and is never sent to SuiteForge."),
            ("Apple Health, your body weight (optional)", "When you add a weigh-in or ask to see your Health weigh-ins, Crescendo asks for permission to read and save your body weight (body mass) in Apple Health. It reads the weigh-ins of the last 12 months, for example those of a connected scale, to show your weight curve in Progress, without copying them into the app, and saves to Apple Health the weigh-ins you log in Crescendo. This data stays in Apple Health on your devices and is never sent to SuiteForge. Erasing your data in Crescendo leaves the weigh-ins already in Apple Health in place."),
            ("Apple Health, your waist size (optional)", "When you take your measurements or ask to see your Health waist size, Crescendo asks for permission to read and save your waist circumference in Apple Health. It reads the waist sizes of the last 12 months to show them with your measurements in Progress, without copying them into the app, and saves to Apple Health the waist size you log in Crescendo. Your other measurements (neck, shoulders, chest, arm, forearm, hips, thigh, calf) stay in Crescendo, on your devices and in your private iCloud. This data is never sent to SuiteForge. Erasing your data in Crescendo leaves the waist sizes already in Apple Health in place."),
            ("Camera and photos (optional)", "When you take a progress photo, Crescendo asks for permission to use the camera. You can also pick a photo with the system photo picker, which gives Crescendo only the photo you choose and needs no permission. Each photo is re-encoded on your iPhone without its metadata (location included) and kept in Crescendo, on your devices and in your private iCloud. Crescendo never saves anything to your photo library, never writes photos to Apple Health and never sends them to SuiteForge. Erasing your data in Crescendo deletes your progress photos from your devices and your iCloud."),
            ("Face ID (optional)", "If you turn on “Lock my photos”, Crescendo asks Face ID (or your iPhone passcode) before showing your progress photos. Authentication is handled by iOS; Crescendo never receives your face data."),
            ("Apple Health, your sleep, HRV and resting heart rate (optional)", "When you tap “Use Health” in the Readiness line of the Today screen, Crescendo asks for permission to read your sleep (last night's asleep time), your heart rate variability (HRV, SDNN) and your resting heart rate in Apple Health. It reads them on your iPhone only, when you open Today, and compares them with your previous 28 days to offer a workout with one fewer set per exercise on tired days. These readings are never saved in Crescendo, never written to Apple Health and never sent to SuiteForge; only the check-in you choose yourself (Great, Okay, Drained) and whether the workout was made lighter are kept with the workout. Crescendo gives no medical advice."),
            ("Notifications (optional)", "A notification with a sound at the end of each rest period during a workout, scheduled locally on your iPhone. Crescendo sends no other notifications."),
        ],
        "privacy_extra": [
            ("Apple Watch", "During a workout, your iPhone and your Apple Watch exchange the workout and the sets you log directly between your own devices, through Apple's WatchConnectivity framework. Nothing goes through a SuiteForge server."),
            ("Apple Intelligence (optional)", "If you describe in a sentence how to adapt today's workout, the sentence is analysed on your iPhone by Apple's on-device language model. It is never sent to SuiteForge, to Apple's servers or to any third party."),
            ("Import, export and erase", "Importing a workout history reads a file you choose, on your iPhone. Exporting creates a CSV or JSON file that you save or share yourself. Settings › Data also lets you erase all your data."),
        ],
    },
    # Landing online before release ("soon"): on release day, drop "status" and set ANNOUNCE = "noctis".
    # Promise only what the app measures (Noctis/ASO/soumission-1.0.md): snoring only phone face down, app open.
    "noctis": {
        "name": "Noctis",
        "full_name": "Snoring & Breathing: Noctis",
        "category_label": "Health & Fitness",
        "schema_category": "HealthApplication",
        "appstore_id": "6773698061",   # live since 17/12/2026
        # The app's lavender is for a dark night palette; links and text use its deep variant.
        "accent": "#624de3", "accent_deep": "#4a37b8", "accent_tint": "#efecff",
        "icon_svg": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
        "updated": "14 November 2026",
        "icloud": False,
        "lifetime": True,
        # Purchases checked on the device with StoreKit 2 (SuiteForgeKit): no RevenueCat.
        "storekit_native": True,
        "family_sharing": False,
        "languages": ["en", "fr"],
        "tagline": "Honest numbers for your nights.",
        "hero_sub": "Heavy breathing is not snoring. Noctis listens to your night on your iPhone and tells you what it really heard: noisy breathing, snoring, or neither. Night after night, see whether a mouthguard, a sleeping position or a habit makes a difference.",
        "seo_title": "Noctis — Snoring & noisy breathing recorder for iPhone",
        "seo_desc": "Noctis tells noisy breathing apart from snoring, on your iPhone, and compares your nights with or without a mouthguard. No account, no tracking.",
        "compare": {
            "checked": "4 December 2026",
            "rivals": ["SnoreLab (iRonfle)", "Noxogy", "Do I Snore or Grind"],
            "rows": [
                ("Data used to track you across other companies' apps and websites", [
                    ("good", "None"), ("bad", "Identifiers, usage data"), ("good", "None"), ("good", "None")]),
                ("Data linked to your identity", [
                    ("good", "None: Data Not Collected"), ("bad", "Contact info, health & fitness, identifiers, user content"),
                    ("bad", "User content"), ("bad", "Contact info")]),
                ("Data collected but not linked to you", [
                    ("good", "None"), ("info", "Diagnostics, usage data"), ("info", "Diagnostics, usage data"), ("info", "Diagnostics, usage data")]),
                ("Advertising, in the App Store age rating", [
                    ("good", "No"), ("bad", "Contains advertising"), ("good", "Not declared"), ("good", "Not declared")]),
                ("In-app purchases listed", [
                    ("good", "$3.99 to $44.99, lifetime option"), ("info", "$5.99 to $59.99"), ("info", "$3.99 to $23.99"), ("good", "None")]),
                ("Apple Watch app", [
                    ("bad", "No"), ("bad", "No"), ("good", "Yes"), ("bad", "No")]),
                ("iPad app", [
                    ("bad", "No"), ("good", "Yes"), ("good", "Yes"), ("good", "Yes")]),
                ("App languages", [
                    ("info", "English, French"), ("good", "17 languages"), ("good", "10 languages"), ("good", "8 languages")]),
            ],
            "summary": "According to their App Store privacy labels, SnoreLab (called iRonfle in France) uses identifiers and usage data to track you across other companies' apps and websites, links health and fitness data, contact info, identifiers and user content to your identity, and declares advertising in its age rating. Noxogy links user content to your identity and Do I Snore or Grind links contact info; all three collect diagnostics and usage data. Noctis collects no data. Noctis's in-app purchases are listed from $3.99 to $44.99, including a lifetime option. In exchange, the three others also run on iPad and come in many more languages, Noxogy has an Apple Watch app, and Do I Snore or Grind lists no in-app purchase.",
            "note": "SnoreLab is the best-known snoring app, with years of nights behind it. Noctis does one thing differently: it keeps noisy breathing apart from snoring, and keeps your nights on your iPhone.",
        },
        "home_blurb": "A night recorder that tells noisy breathing apart from snoring, and shows “not measured” rather than a false zero. Compare your nights with or without a mouthguard.",
        "home_pills": ["Snoring vs. breathing", "Mouthguard comparison", "On-device analysis", "No account"],
        "price_note": "Free download · last 7 nights free · Premium or lifetime",
        "highlights": [
            ("2 measures", "Noisy breathing and snoring, kept apart"),
            ("Never 0", "What couldn't be measured says “not measured”"),
            ("7 nights", "Of history free, both measures included"),
            ("0", "Accounts, ads or trackers"),
        ],
        "features": [
            ("Breathing loudly is not snoring", "Noisy breathing, a regular and audible breath, is measured all night, even with the phone locked. Snoring counts only the sounds that iOS's built-in sound classifier confirms as snoring, while Noctis stays open with the phone face down.", '<path d="M3 12h2l2-6 3 12 3-9 2 5 2-2h4"/>'),
            ("“Not measured”, never a false zero", "With the phone locked, iOS doesn't allow the snoring analysis. Noctis says so: snoring shows as “not measured”, and noisy breathing is still counted. You never read a reassuring zero for a night it couldn't hear.", '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'),
            ("With or without your mouthguard", "Tag your evenings: mouthguard, alcohol, coffee, exercise, late meal. Trends then compare the nights with and without, for snoring and noisy breathing. A comparison, not a diagnosis. Premium.", '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
            ("Your morning in one look", "How long you snored and breathed noisily, and their share of the night, on a chart from bedtime to waking. Replay short audio extracts of the notable moments, recorded when the phone lies face down.", '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/>'),
            ("Your breathing, hour by hour", "The detailed breathing analysis shows your breathing rate and its irregularities, hour by hour, next to your notes and the evening's habits. Discover articles cover sleeping position, alcohol, oral appliances and nasal hygiene. Premium.", '<path d="M3 8h10a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7"/>'),
            ("Your nights stay yours", "No account, no ads, no tracking. The sound is analysed on your iPhone and recordings never leave it. If you want, Premium saves your nights to the Health app. Noctis is not a medical device.", '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'),
        ],
        "steps": [
            ("Start your night", "Tap Start, plug in your phone and lay it face down without locking it. The screen turns off by itself."),
            ("Sleep", "Noctis listens on your iPhone. Snoring is counted after a three-minute settling period."),
            ("Read your morning", "Snoring and noisy breathing, the night's chart and the extracts to replay. Tag the evening to compare later."),
        ],
        "faq": [
            ("Is Noctis free?", "Yes, to download and to use: the free version keeps your last 7 nights, with both measures and the audio extracts. Premium adds unlimited history, trends over several nights (including the with-or-without comparison), the detailed breathing analysis, the Discover articles and saving your nights to the Health app: a monthly subscription, a yearly subscription with a 7-day free trial, or a one-time lifetime purchase."),
            ("How is noisy breathing different from snoring?", "Noisy breathing is regular, audible breathing; snoring is the rattling sound of the airway vibrating. Counted together, they make a night look much worse than it is. Noctis keeps them apart: snoring counts only the seconds that Apple's built-in sound classifier confirms as snoring, on your iPhone."),
            ("Why does Noctis say “not measured”?", "When the phone is locked, iOS stops the sound classifier that confirms snoring. Rather than show 0, Noctis shows snoring as “not measured” for that night and keeps measuring noisy breathing. To measure snoring too, start the night and lay the phone face down without locking it: the screen turns off by itself."),
            ("Can Noctis tell whether my mouthguard works?", "It can show you whether your nights change. Tag the nights you wear it, and Trends compares the average snoring and noisy breathing per night with and without it. It is a comparison of your own nights, not a diagnosis: talk to your dentist or doctor about your device."),
            ("How is Noctis different from SnoreLab (iRonfle)?", "Noctis keeps noisy breathing apart from snoring, and shows “not measured” rather than 0 when the phone was locked. According to their App Store privacy labels, Noctis collects no data, while SnoreLab uses data to track you across other companies' apps and websites and links health and fitness data to your identity. SnoreLab runs on iPad, comes in 17 languages and has many more nights behind it; Noctis is iPhone only, in English and French."),
            ("Does Noctis detect sleep apnea?", "No. Noctis is not a medical device and does not diagnose or treat sleep apnea or any other condition. If you are worried about your snoring, your breathing at night or daytime sleepiness, see a healthcare professional."),
            ("Are my recordings uploaded?", "No. The sound is analysed on your iPhone as it comes in and is not kept, except short extracts of notable moments, saved in the app so you can replay them. There is no account and no server: your nights stay on your device. Its App Store privacy label is “Data Not Collected”."),
            ("Does Noctis drain my battery?", "A night of listening uses about half the battery, so plug your phone in before you sleep."),
            ("Which languages does Noctis support?", "English and French."),
        ],
        # The microphone is the one permission Noctis can't do without: the privacy checklist says so.
        "perm_check": ("Only the microphone is needed, during the nights you start", "Seul le micro est nécessaire, pendant les nuits que vous lancez"),
        "hero_shot_alt": "Noctis session summary for Thursday, December 3: the night's chart, 20 seconds of snoring and 48 minutes of noisy breathing",
        "shots_w": 620, "shots_h": 1348,
        "shots": [
            ("shot-1.webp", "Noctis night with the phone locked: snoring shown as not measured, 1h05 of noisy breathing"),
            ("shot-2.webp", "Noctis Trends, With or without mouthguard: 55% less snoring and 35% less noisy breathing on the nights with it"),
            ("shot-3.webp", "Noctis Trends, Weeks view: snoring and noisy breathing week by week"),
            ("shot-4.webp", "Noctis Breathing tab: breathing hour by hour, notes and the evening's habits"),
            ("shot-5.webp", "Noctis Discover: articles on sleeping position, alcohol, oral appliances and the nose"),
        ],
        "permissions": [
            ("Microphone", "Noctis uses the microphone only during a night you start, to measure noisy breathing and, while the app stays open with the phone face down, snoring. The sound is analysed on your iPhone as it comes in and is not kept, except short audio extracts of notable moments (only when the phone lies face down), saved in the app so you can replay them. No sound is ever uploaded. Without the microphone, Noctis cannot measure your night."),
            ("Apple Health (optional, Premium)", "If you turn on Health sync in Settings, Noctis asks for permission to save each night's sleep period and average breathing rate to Apple Health, and to read your sleep analysis. This version of Noctis does not read any Health data. This data stays in Apple Health on your devices and is never sent to SuiteForge."),
            ("Notifications (optional)", "An evening bedtime reminder, if you turn it on, scheduled locally on your iPhone. Noctis sends no other notifications."),
        ],
        "privacy_extra": [
            ("Your nights and audio extracts", "Each night's measurements (sound level, noisy breathing, snoring, breathing rate), your notes and evening habits, and the audio extracts are stored only on your device. They are never sent to SuiteForge or to anyone else. Deleting the app deletes them."),
            ("Sound analysis on your iPhone", "Noisy breathing is detected by Noctis's own signal processing, and snoring is confirmed by Apple's built-in sound classifier (SoundAnalysis). Both run on your iPhone, with no server and no third-party service."),
        ],
    },
}

# Page order of the apps (footer, sitemap, "more apps") and the home page bento.
ORDER = ["jezko", "keepcontact", "crescendo", "fastclear", "routineflow", "walkquest", "noctis"]
# Apps with their legal pages online but no landing yet (privacy and terms needed for App Review).
LEGAL_ONLY = []
HOME_LAYOUT = [("jezko", "feature"), ("keepcontact", "half"), ("fastclear", "half"), ("crescendo", "feature"), ("routineflow", "half"), ("walkquest", "half"), ("noctis", "feature")]
HOME_FAN = ["keepcontact", "jezko", "fastclear"]
# Home banner: the app just released (empty: the next "coming soon" app). Change it at each launch.
ANNOUNCE = "noctis"   # released 17/12/2026

TODAY = datetime.date.today().isoformat()
# Replaced in write() by the date the page content last changed (see DATES_FILE).
MODIFIED = "__DATE_MODIFIED__"
DATES_FILE = os.path.join(ROOT, ".page-dates.json")
CONTACT = "suiteforgeops@gmail.com"
# IndexNow (Bing, Yandex, Seznam, Naver): this key is published at /<key>.txt to prove the site is ours.
# indexnow.py sends the pages changed on a given day. Not secret: anyone can read the file.
INDEXNOW_KEY = "0129f6eb3246014fe60e7fb9196cd18a"
# Legal publisher: SuiteForge is a trade name, not a company. Same identity as the App Store
# "trader" details (EU Digital Services Act) of the apps.
PUBLISHER = "Nicolas Dojcilovic"
ADDRESS = ["68 rue du Colonel de Rochebrune", "92380 Garches", "France"]
ORG_ID = f"{DOMAIN}/#organization"

# ---------------------------------------------------------------------------
# LANGUAGES
# English at the root, French under /fr/. Each page is built once per language;
# LANG says which one is being built, and every visible string goes through T().
# ---------------------------------------------------------------------------
LANGS = ["en", "fr"]
# German exists for the Ježko page only. Turn it on the day the German version of Ježko is on the App Store
# (texts in content_de.py), then build, push, and point Ježko's German share link to /de/jezko/.
GERMAN_LIVE = False
GERMAN_PAGES = [("app", "jezko")]
LANG = "en"
LOCALE = {"en": "en_US", "fr": "fr_FR", "de": "de_DE"}
LANG_LABEL = {"en": ("EN", "English"), "fr": ("FR", "Français"), "de": ("DE", "Deutsch")}
LEGAL_SLUG = {"privacy": {"en": "privacy", "fr": "confidentialite"},
              "terms": {"en": "terms", "fr": "conditions"}}
MONTHS_FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
             "septembre", "octobre", "novembre", "décembre"]
MONTHS_DE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
             "September", "Oktober", "November", "Dezember"]

def langs_of(key):
    """The languages a page exists in."""
    return LANGS + (["de"] if GERMAN_LIVE and key in GERMAN_PAGES else [])

def T(en, fr):
    """The string for the language being built."""
    if LANG == "de":
        return DE_STRINGS[en]
    return fr if LANG == "fr" else en

def page_path(key, lang=None):
    """Site path of a page. key: "home", ("notice",), ("app", slug), ("legal", slug, "privacy"|"terms")
    or ("journey", id) for a WalkQuest journey."""
    lang = lang or LANG
    if lang == "de" and key not in GERMAN_PAGES:
        lang = "en"   # no German version: the English page
    base = {"fr": "/fr", "de": "/de"}.get(lang, "")
    if key == "home":
        return f"{base}/"
    if key[0] == "app":
        return f"{base}/{key[1]}/"
    if key[0] == "notice":
        return f"{base}/{'mentions-legales' if lang == 'fr' else 'legal-notice'}/"
    if key[0] == "about":
        return f"{base}/{'pourquoi' if lang == 'fr' else 'why'}/"
    if key[0] == "guide":
        return f"{base}/guides/{GUIDE_BY_ID[key[1]]['slug'][lang]}/"
    if key[0] == "guides":
        return f"{base}/guides/"
    if key[0] == "journey":
        return f"{base}/walkquest/v/{key[1]}/"
    if key[0] == "shared_routine":
        return f"{base}/routineflow/r/"
    if key[0] == "templates":
        return f"{base}/routineflow/routines/"
    if key[0] == "template":
        return f"{base}/routineflow/routines/{key[1].replace('_', '-')}/"
    return f"{base}/{key[1]}/{LEGAL_SLUG[key[2]][lang]}/"

def page_url(key, lang=None):
    return DOMAIN + page_path(key, lang)

def file_of(key, lang):
    return page_path(key, lang).lstrip("/") + "index.html"

def human_date(day):
    """'14 October 2026' -> as written in the language being built."""
    if LANG == "en":
        return day
    d = datetime.datetime.strptime(day, "%d %B %Y").date()
    if LANG == "de":
        return f"{d.day}. {MONTHS_DE[d.month - 1]} {d.year}"
    return f"{'1er' if d.day == 1 else d.day} {MONTHS_FR[d.month - 1]} {d.year}"

def A(slug):
    """The app's content in the language being built: its texts over the English entry."""
    a = APPS[slug]
    texts = {"fr": FR_APPS, "de": DE_APPS}.get(LANG, {}).get(slug)
    if LANG == "de" and not texts:
        texts = {"category_label": DE_CATEGORIES[slug]}   # shown in "more apps"
    if not texts:
        return a
    m = dict(a)
    for k, v in texts.items():
        if k == "features":
            assert len(v) == len(a["features"]), slug
            m[k] = [(t, d, ico) for (t, d), (_, _, ico) in zip(v, a["features"])]
        elif k == "shots":
            assert len(v) == len(a["shots"]), slug
            m[k] = [(fn, alt) for alt, (fn, _) in zip(v, a["shots"])]
        elif k == "compare":
            c = dict(a["compare"])
            assert len(v["rows"]) == len(c["rows"]), slug
            c["rows"] = [(label, [(state, txt) for txt, (state, _) in zip(texts, cells)])
                         for (label, texts), (_, cells) in zip(v["rows"], c["rows"])]
            c.update({x: v[x] for x in ("summary", "note", "source") if x in v})
            m[k] = c
        else:
            m[k] = v
    return m

# ---------------------------------------------------------------------------
# HELPERS
# ---------------------------------------------------------------------------
def esc(s):
    return html.escape(s, quote=True)

def jsonstr(s):
    return json.dumps(s, ensure_ascii=False)

def released(slug):
    return bool(APPS[slug].get("appstore_id")) and APPS[slug].get("status") != "soon"

def appstore_url(slug):
    country = {"fr": "fr/", "de": "de/"}.get(LANG, "")
    return f"https://apps.apple.com/{country}app/id{APPS[slug]['appstore_id']}"

def theme(a):
    return f"--accent:{a['accent']};--accent-deep:{a['accent_deep']};--accent-tint:{a['accent_tint']};"

def ver(path):
    """Cache-busting URL for a local file: /path?v=<content hash>, so browsers
    pick up a new screenshot or icon right after a deploy."""
    with open(os.path.join(ROOT, path.lstrip("/")), "rb") as f:
        return f"{path}?v={hashlib.md5(f.read()).hexdigest()[:8]}"

def has(path):
    return os.path.isfile(os.path.join(ROOT, path.lstrip("/")))

def shot(slug, fn):
    """Screenshot path: the capture in the page's language (<slug>/screenshots/fr/), when it exists."""
    if LANG != "en" and has(f"/{slug}/screenshots/{LANG}/{fn}"):
        return f"/{slug}/screenshots/{LANG}/{fn}"
    return f"/{slug}/screenshots/{fn}"

def og_image(slug=None):
    """Share image made by make_og.py: per app and per language when present."""
    suffix = "" if LANG == "en" else f"-{LANG}"
    for path in ([f"/{slug}/og{suffix}.png", f"/{slug}/og.png"] if slug else []) + [f"/assets/og-suiteforge{suffix}.png", "/assets/og-suiteforge.png"]:
        if has(path):
            return DOMAIN + ver(path)

ICON = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "left": '<path d="M15 18l-6-6 6-6"/>',
    "right": '<path d="M9 18l6-6-6-6"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8-7 9-4-1-7-4.5-7-9V6l7-3z"/>',
    "noeye": '<path d="M3 3l18 18"/><path d="M10.6 5.1A9 9 0 0 1 21 12c-.5 1-1.1 1.9-1.9 2.6M6.6 6.6A9 9 0 0 0 3 12a9 9 0 0 0 12.5 4.3"/>',
    "check": '<path d="M5 13l4 4L19 7"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/><path d="M3 3l18 18"/>',
    "device": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
}

def svg(name, sw="2"):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON.get(name, name)}</svg>'

MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="sfg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#5d8270"/><stop offset="1" stop-color="#3c5648"/></linearGradient></defs>'
        '<rect width="32" height="32" rx="9" fill="url(#sfg)"/>'
        '<path d="M21 11.6c-.5-1.9-2.3-3.1-4.6-3.1h-1.1a3.9 3.9 0 0 0 0 7.8h1.4a3.9 3.9 0 0 1 0 7.8h-1.1c-2.3 0-4.1-1.2-4.6-3.1" '
        'fill="none" stroke="#fbf9f4" stroke-width="2.8" stroke-linecap="round"/></svg>')

APPLE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.5 1.6c.1 1-.3 2-1 2.8-.7.8-1.8 1.4-2.8 1.3-.1-1 .4-2 1-2.7.7-.8 1.9-1.4 2.8-1.4zM19 17c-.4 1-.6 1.4-1.1 2.3-.8 1.3-1.9 2.9-3.3 2.9-1.2 0-1.5-.8-3.2-.8s-2 .8-3.2.8c-1.4 0-2.4-1.4-3.2-2.7-2.2-3.5-2.5-7.6-1.1-9.8 1-1.6 2.6-2.5 4.1-2.5 1.5 0 2.4.8 3.6.8 1.1 0 1.8-.8 3.5-.8 1.3 0 2.7.7 3.7 2-3.2 1.8-2.7 6.4.5 7.8z"/></svg>'

# ---------------------------------------------------------------------------
# SHARED PARTIALS
# ---------------------------------------------------------------------------
def appstore_badge(slug):
    a = A(slug)
    if not released(slug):
        return f'''<span class="appstore appstore--soon" role="note">{APPLE}<span><small>{T("Coming soon", "Bientôt sur l'")}</small><strong>App Store</strong></span></span>'''
    return (f'''<a class="appstore" href="{appstore_url(slug)}" aria-label="{T(f"Download {esc(a['name'])} on the App Store", f"Télécharger {esc(a['name'])} dans l'App Store")}">'''
            f'''{APPLE}<span><small>{T("Download on the", "Télécharger dans l'")}</small><strong>App Store</strong></span></a>''')

def icon_img(slug, size, cls="", lazy=True):
    a = APPS[slug]
    return (f'<img class="{cls}" src="{ver(f"/{slug}/icon.webp")}" alt="{T("{name} app icon", "Icône de l’app {name}").format(name=esc(a["name"]))}" width="{size}" height="{size}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async">')

def icon_block(slug, size=56, lazy=True):
    """The real App Store icon (<slug>/icon.webp) if present, else the SVG placeholder."""
    a = APPS[slug]
    r = int(size * 0.27)
    if has(f"/{slug}/icon.webp"):
        return (f'<div class="app-icon app-icon--real" style="width:{size}px;height:{size}px;border-radius:{r}px;">'
                f'{icon_img(slug, size, lazy=lazy)}</div>')
    return (f'<div class="app-icon" style="width:{size}px;height:{size}px;border-radius:{r}px;">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{a["icon_svg"]}</svg></div>')

def phone(slug, alt=None, cls="", eager=False, attrs=""):
    """Phone frame around the app's hero screenshot. eager: True (first screen, high priority), "now" (load
    at once, normal priority) or False (lazy)."""
    a = A(slug)
    alt = alt if alt is not None else (a.get("hero_shot_alt") or a["name"])
    load = 'loading="eager" fetchpriority="high"' if eager is True else 'loading="eager"' if eager == "now" else 'loading="lazy"'
    return (f'<div class="phone phone--shot {cls}"{attrs}><div class="phone-screen">'
            f'<img src="{ver(shot(slug, "hero-home.webp"))}" alt="{esc(alt)}" width="680" height="1478" {load} decoding="async">'
            f'</div></div>')

def head(title, desc, key, *, body_style="", jsonld=(), extra_head="", og=None, og_alt="", favicon=None, robots="index, follow, max-image-preview:large"):
    canonical = page_url(key)
    og = og or og_image()
    blocks = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False, separators=(",", ":"))}</script>' for j in jsonld)
    fav = favicon or '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{page_url(key, l)}">' for l in langs_of(key))
    other_locales = "\n".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in langs_of(key) if l != LANG)
    return f'''<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{page_url(key, "en")}">
<meta name="theme-color" content="#f7f3ec" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#13110e" media="(prefers-color-scheme: dark)">
<meta name="author" content="SuiteForge">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SuiteForge">
<meta property="og:locale" content="{LOCALE[LANG]}">
{other_locales}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt or title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og}">
{fav}
<link rel="apple-touch-icon" href="{ver('/assets/apple-touch-icon.png')}">
<link rel="preload" href="/assets/fonts/fraunces-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/hanken-grotesk-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver('/assets/styles.css')}">
{lang_switch_style(key)}<script>document.documentElement.classList.add("js")</script>
{extra_head}
{blocks}
</head>
<body{f' style="{body_style}"' if body_style else ''}>
<a class="skip" href="#main">{T("Skip to content", "Aller au contenu")}</a>'''

def lang_switch(key):
    """Links to the same page in its other languages."""
    return "\n      ".join(
        f'<a class="lang" href="{page_path(key, l)}" hreflang="{l}" lang="{l}" aria-label="{LANG_LABEL[l][1]}">{LANG_LABEL[l][0]}</a>'
        for l in langs_of(key) if l != LANG)

def lang_switch_style(key):
    """Two language links must fit next to the menu on a small phone. Kept out of styles.css: only
    the pages that exist in three languages need it, and a new styles.css re-dates every page."""
    if len(langs_of(key)) < 3:
        return ""
    return ("<style>.nav .lang + .lang{margin-left:-16px}"
            "@media (max-width:520px){.nav{gap:11px}.nav .lang + .lang{margin-left:-4px}}</style>\n")

def site_header(key, slug=None):
    cta = ""
    if slug:
        a = A(slug)
        if released(slug):
            cta = f'<a class="btn btn-primary btn-sm" href="{appstore_url(slug)}">{T(f"Get {esc(a['name'])}", f"Obtenir {esc(a['name'])}")}</a>'
        else:
            cta = f'<a class="btn btn-ghost btn-sm" href="#get">{T("Coming soon", "Bientôt")}</a>'
    home = page_path("home")
    current = ' aria-current="page"' if key == "home" else ""
    return f'''<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{home}"{current}>{MARK} SuiteForge</a>
    <nav class="nav" aria-label="{T("Main", "Navigation principale")}">
      <a href="{home}#apps">Apps</a>
      <a href="{page_path(("guides",))}">Guides</a>
      <a href="{page_path(("about",))}" class="hide-sm">{T("Why", "Pourquoi")}</a>
      <a href="{home}#privacy" class="hide-sm">{T("Privacy", "Confidentialité")}</a>
      <a href="{home}#faq" class="hide-sm">FAQ</a>
      {lang_switch(key)}
      {cta}
    </nav>
  </div>
</header>'''

def site_footer(slug=None):
    home = page_path("home")
    apps = "".join(
        f'<li><a href="{page_path(("app", s))}">{icon_img(s, 20)}{esc(APPS[s]["name"])}{"" if released(s) else " <span class=\"tag-soon\">" + T("Soon", "Bientôt") + "</span>"}</a></li>'
        for s in ORDER)
    if slug:
        col = f'''<h4>{esc(APPS[slug]["name"])}</h4>
        <ul>
          <li><a href="{page_path(("legal", slug, "privacy"))}">{T("Privacy Policy", "Politique de confidentialité")}</a></li>
          <li><a href="{page_path(("legal", slug, "terms"))}">{T("Terms of Use", "Conditions d'utilisation")}</a></li>
          <li><a href="mailto:{CONTACT}?subject={esc(APPS[slug]["name"])}">{T("Support", "Assistance")}</a></li>
          <li><a href="{page_path(("notice",))}">{T("Legal notice", "Mentions légales")}</a></li>
        </ul>'''
    else:
        col = f'''<h4>SuiteForge</h4>
        <ul>
          <li><a href="{page_path(("guides",))}">Guides</a></li>
          <li><a href="{page_path(("about",))}">{T("Why SuiteForge", "Pourquoi SuiteForge")}</a></li>
          <li><a href="{FOUNDER_LINKEDIN}" rel="me noopener" target="_blank">{T("Nicolas on LinkedIn", "Nicolas sur LinkedIn")}</a></li>
          <li><a href="{home}#privacy">{T("Our privacy approach", "Notre approche de la vie privée")}</a></li>
          <li><a href="{home}#faq">FAQ</a></li>
          <li><a href="mailto:{CONTACT}">Contact</a></li>
          <li><a href="{page_path(("notice",))}">{T("Legal notice", "Mentions légales")}</a></li>
        </ul>'''
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="{home}">{MARK} SuiteForge</a>
        <p class="muted" style="margin-top:16px;max-width:36ch;font-size:.97rem;">{T("Privacy-first iPhone apps for a calmer life. An independent studio, one focused tool at a time.", "Des apps iPhone respectueuses de la vie privée, pour une vie plus sereine. Un studio indépendant, un outil à la fois.")}</p>
      </div>
      <div>
        <h4>Apps</h4>
        <ul>{apps}</ul>
      </div>
      <div>
        {col}
      </div>
    </div>
    <div class="foot-base">
      <span>© {datetime.date.today().year} SuiteForge. {T("All rights reserved.", "Tous droits réservés.")}</span>
      <span>{T("Made in France · No accounts · No tracking", "Conçu en France · Sans compte · Sans pistage")}</span>
    </div>
  </div>
</footer>'''

def scripts():
    return f'<script src="{ver("/assets/reveal.js")}" defer></script>\n</body>\n</html>'

def org_jsonld():
    return {
        "@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID,
        "name": "SuiteForge", "url": f"{DOMAIN}/",
        "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/logo.png", "width": 512, "height": 512},
        "email": CONTACT,
        "description": T("Independent studio making privacy-first iPhone apps for health, wellness, productivity and education. No accounts, no tracking, data stored on-device.",
                         "Studio indépendant qui crée des apps iPhone respectueuses de la vie privée : santé, bien-être, productivité et éducation. Sans compte, sans pistage, données sur l'appareil."),
        "foundingLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressCountry": "FR"}},
        "founder": {"@type": "Person", "@id": FOUNDER_ID, "name": PUBLISHER, "url": page_url(("about",)),
                    **({"sameAs": [FOUNDER_LINKEDIN]} if FOUNDER_LINKEDIN else {})},
        "sameAs": [f"https://apps.apple.com/app/id{APPS[s]['appstore_id']}" for s in ORDER if released(s)],
    }

def app_jsonld(slug):
    a = A(slug)
    canonical = page_url(("app", slug))
    d = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "@id": f"{canonical}#app",
        "name": a["name"], "alternateName": a["full_name"],
        "operatingSystem": "iOS", "applicationCategory": a["schema_category"],
        "description": a["seo_desc"], "url": canonical,
        "image": DOMAIN + ver(f"/{slug}/icon.webp"),
        "screenshot": [DOMAIN + ver(shot(slug, fn)) for fn, _ in a["shots"] if has(f"/{slug}/screenshots/{fn}")],
        "inLanguage": a.get("languages", ["en", "fr"]),
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": T("USD", "EUR"), "category": "free"},
        "publisher": {"@id": ORG_ID}, "author": {"@id": ORG_ID},
    }
    if released(slug):
        d["installUrl"] = d["downloadUrl"] = appstore_url(slug)
        d["offers"]["url"] = appstore_url(slug)
        d["offers"]["availability"] = "https://schema.org/InStock"
    else:
        d["offers"]["availability"] = "https://schema.org/PreOrder"
    if a.get("kids"):
        d["audience"] = {"@type": "PeopleAudience", "suggestedMinAge": 6}
        d["educationalLevel"] = T("Beginner to upper intermediate (CEFR A1 to B2)", "Débutant à intermédiaire avancé (CECRL A1 à B2)")
        d["teaches"] = T("Serbian language, Latin and Cyrillic alphabets", "Langue serbe, alphabets latin et cyrillique")
    return d

def iso(day):
    """'14 October 2026' -> '2026-10-14'."""
    return datetime.datetime.strptime(day, "%d %B %Y").date().isoformat()

def webpage_jsonld(key, name, about=None, reviewed=None):
    url = page_url(key)
    d = {"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url, "name": name,
         "inLanguage": LANG, "isPartOf": {"@id": f"{DOMAIN}/#website"}, "dateModified": MODIFIED}
    if about:
        d["about"] = {"@id": about}
    if reviewed:
        d["lastReviewed"] = reviewed
    return d

def faq_jsonld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faq]}

def crumbs_jsonld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(ans)}</p></details>" for q, ans in faq)

def and_list(names):
    return ", ".join(names[:-1]) + T(" and ", " et ") + names[-1]

# ---------------------------------------------------------------------------
# LANDING PAGE
# ---------------------------------------------------------------------------
def build_shots(slug):
    a = A(slug)
    available = [(fn, alt) for fn, alt in a.get("shots") or [] if has(f"/{slug}/screenshots/{fn}")]
    if not available:
        return ""
    w, h = a.get("shots_w", 620), a.get("shots_h", 1347)
    imgs = "".join(
        f'<figure class="shot"><img src="{ver(shot(slug, fn))}" alt="{esc(alt)}" '
        f'width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
        for fn, alt in available)
    return f'''
<section class="shots-section" data-shots aria-labelledby="shots-title">
  <div class="shots-head">
    <div>
      <p class="eyebrow reveal">{T("See it in action", "En images")}</p>
      <h2 class="reveal" id="shots-title">{T(f"Real screens from {esc(a['name'])}.", f"Les vrais écrans de {esc(a['name'])}.")}</h2>
    </div>
    <div class="shots-nav">
      <button type="button" data-prev aria-label="{T("Previous screenshots", "Captures précédentes")}">{svg("left")}</button>
      <button type="button" data-next aria-label="{T("Next screenshots", "Captures suivantes")}">{svg("right")}</button>
    </div>
  </div>
  <div class="shots" role="list" aria-label="{T(f"{esc(a['name'])} screenshots", f"Captures d'écran de {esc(a['name'])}")}" tabindex="0">{imgs}</div>
</section>'''

def app_tiles(skip=None, reveal=True):
    return "".join(f'''<a class="card{' reveal' if reveal else ''} themed" href="{page_path(("app", s))}" style="{theme(APPS[s])}display:flex;gap:16px;align-items:center;padding:20px 22px;">
        {icon_block(s, 52)}
        <div><div class="app-card-cat">{esc(A(s)['category_label'])}</div><h3 style="font-size:1.18rem;margin-top:2px;">{esc(APPS[s]['name'])}</h3></div>
      </a>''' for s in ORDER if s != skip)

def more_apps(slug):
    return f'''<section class="section-sm">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">{T("More from SuiteForge", "Les autres apps SuiteForge")}</p><h2 class="reveal" style="font-size:clamp(1.6rem,3vw,2.2rem);">{T("Same principles, other corners of life.", "Mêmes principes, d'autres moments de la vie.")}</h2></div>
    <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;">{app_tiles(slug)}</div>
  </div>
</section>'''

def build_compare(slug):
    """Comparison table vs the main competitors (facts from their App Store pages), or ''."""
    a = A(slug)
    c = a.get("compare")
    if not c:
        return ""
    mark = {"good": svg("check", "3"), "bad": svg('<path d="M6 6l12 12M18 6L6 18"/>', "3"), "info": ""}
    def cell(state, text, ours=False):
        return f'<td class="cmp-{state}{" cmp-us" if ours else ""}"><span class="cmp-mark" aria-hidden="true">{mark[state]}</span>{esc(text)}</td>'
    head_cells = (f'<th scope="col" class="cmp-us"><span class="cmp-app">{icon_img(slug, 28)}{esc(a["name"])}</span></th>'
                  + "".join(f'<th scope="col">{esc(r)}</th>' for r in c["rivals"]))
    rows = "".join(
        f'<tr><th scope="row">{esc(label)}</th>{cell(*cells[0], ours=True)}{"".join(cell(*x) for x in cells[1:])}</tr>'
        for label, cells in c["rows"])
    names = and_list(c["rivals"])
    source = T("Source: each app's page on the US App Store, checked on {date}.",
               "Source : la fiche de chaque app sur l'App Store français, consultée le {date}.").format(date=esc(human_date(c["checked"])))
    caveat = T("Privacy details are declared by each developer and are not verified by Apple; prices vary by country and change over time. {names} are trademarks of their respective owners; SuiteForge is not affiliated with them.",
               "Les informations de confidentialité sont déclarées par chaque développeur et ne sont pas vérifiées par Apple ; les prix varient selon le pays et dans le temps. {names} sont des marques de leurs propriétaires respectifs ; SuiteForge n'y est pas affilié.").format(names=esc(names))
    return f'''
<section class="section" id="compare">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">{T("How it compares", "Face aux alternatives")}</p><h2 class="reveal">{esc(a['name'])} vs {esc(names)}</h2>
      <p class="lede reveal">{esc(c['note'])}</p></div>
    <div class="cmp-wrap reveal" tabindex="0" role="region" aria-label="{T(f"Comparison of {esc(a['name'])} with {esc(names)}", f"Comparaison de {esc(a['name'])} avec {esc(names)}")}">
      <table class="cmp">
        <thead><tr><td></td>{head_cells}</tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    {f'<p class="cmp-summary reveal"><strong>{T("In short.", "En bref.")}</strong> {esc(c["summary"])}</p>' if c.get("summary") else ""}
    <p class="faint reveal" style="margin-top:16px;max-width:80ch;">{source}{(" " + esc(c["source"])) if c.get("source") else ""} {caveat}</p>
  </div>
</section>'''

def templates_teaser(slug):
    """RoutineFlow only: link to the ready-made routine pages."""
    if slug != "routineflow":
        return ""
    names = and_list([t["name"][LANG] for t in ROUTINE_TEMPLATES if not t["premium"]])
    return f'''<section class="section-sm">
  <div class="wrap narrow reveal" style="text-align:center;">
    <p class="eyebrow">{T("Ready-made routines", "Routines prêtes à l'emploi")}</p>
    <h2 style="margin-top:10px;">{T(f"{len(ROUTINE_TEMPLATES)} routines to start from", f"{len(ROUTINE_TEMPLATES)} routines pour commencer")}</h2>
    <p style="margin-top:12px;">{T(f"Morning, evening, focus, body and quick breaks, with their steps and durations. Free: {names}.", f"Matin, soir, concentration, corps et pauses express, avec leurs étapes et leurs durées. Gratuites : {names}.")}</p>
    <p style="margin-top:18px;"><a class="btn btn-ghost" href="{page_path(("templates",))}">{T("See the routines", "Voir les routines")} {svg("arrow")}</a></p>
  </div>
</section>'''

def build_landing(slug):
    a = A(slug)
    key = ("app", slug)
    name = esc(a["name"])

    extra_head = ""
    if has(f"/{slug}/screenshots/hero-home.webp"):
        extra_head += f'<link rel="preload" as="image" href="{ver(shot(slug, "hero-home.webp"))}" fetchpriority="high">\n'
        back = next((fn for fn, _ in a["shots"] if has(f"/{slug}/screenshots/{fn}")), None)
        visual = f'''<div class="hero-visual">
          <span class="ring"></span><span class="ring"></span>
          <div class="duo">
            {phone(slug, eager=True)}
            {f'<div class="phone phone--shot back" aria-hidden="true"><div class="phone-screen"><img src="{ver(shot(slug, back))}" alt="" width="620" height="1347" loading="lazy" decoding="async"></div></div>' if back else ''}
          </div>
        </div>'''
    else:
        visual = f'<div class="hero-visual"><div class="phone"><div class="phone-screen"><div class="phone-notch"></div>{a.get("mock", "")}</div></div></div>'
    if released(slug):
        extra_head += f'<meta name="apple-itunes-app" content="app-id={a["appstore_id"]}">\n'
    favicon = f'<link rel="icon" type="image/webp" href="{ver(f"/{slug}/icon.webp")}">' if has(f"/{slug}/icon.webp") else None

    highlights = ""
    if a.get("highlights"):
        highlights = '<section class="section-sm" style="padding-top:0;"><div class="wrap"><div class="highlights reveal">' + "".join(
            f'<div class="highlight"><b>{esc(b)}</b><span>{esc(t)}</span></div>' for b, t in a["highlights"]) + '</div></div></section>'

    n = len(a["features"])
    features = "".join(
        f'''<div class="card reveal{' wide' if (n % 2 and i == n - 1) else ''}" style="--d:{(i % 2) * .08:.2f}s">
          <div class="feature-ico">{svg(ico, "1.8")}</div>
          <h3>{esc(t)}</h3><p>{esc(d)}</p>
        </div>''' for i, (t, d, ico) in enumerate(a["features"]))
    steps = "".join(
        f'<div class="step reveal" style="--d:{i * .1:.1f}s"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
        for i, (t, d) in enumerate(a["steps"]))
    perms = "".join(
        f'<div class="perm reveal"><h3>{svg("lock")}{esc(p)}</h3><p>{esc(d)}</p></div>' for p, d in a["permissions"])

    if released(slug):
        getbar = f'''<div class="getbar" role="complementary" aria-label="{T(f"Get {name}", f"Obtenir {name}")}">
  {icon_img(slug, 40)}<div><strong>{name}</strong><span>{esc(a["price_note"])}</span></div>
  <a class="btn btn-primary btn-sm" href="{appstore_url(slug)}">{T("Get", "Obtenir")}</a>
</div>'''
        cta_title = T(f"Start with {name} today.", f"Commencez avec {name} dès aujourd'hui.")
        cta_text = T("Free to download. No account. Your data stays yours.", "Gratuit à télécharger. Sans compte. Vos données restent les vôtres.")
    else:
        getbar = ""
        cta_title = T(f"{name} is coming to the App Store.", f"{name} arrive bientôt sur l'App Store.")
        cta_text = T("Very soon on iPhone. No account, no ads, and your data stays on your device.", "Très bientôt sur iPhone. Sans compte, sans publicité, et vos données restent sur votre appareil.")

    reviewed = iso(a["compare"]["checked"]) if a.get("compare") else None
    jsonld = [app_jsonld(slug), webpage_jsonld(key, a["seo_title"], f"{page_url(key)}#app", reviewed), faq_jsonld(a["faq"]),
              crumbs_jsonld([("SuiteForge", page_url("home")), (a["name"], page_url(key))])]

    return f'''{head(a['seo_title'], a['seo_desc'], key, body_style=theme(a), jsonld=jsonld, extra_head=extra_head, og=og_image(slug), og_alt=f"{a['name']} : {a['tagline']}" if LANG == "fr" else f"{a['name']}: {a['tagline']}", favicon=favicon)}
{site_header(key, slug)}
<main id="main">
<section class="app-hero">
  <div class="wrap">
    <div class="app-hero-grid">
      <div>
        <div class="app-id">
          {icon_block(slug, 76, lazy=False)}
          <div>
            <div class="app-cat">{esc(a['category_label'])} · iPhone{'' if released(slug) else ' · <span class="tag-soon" style="vertical-align:1px;">' + T("Coming soon", "Bientôt disponible") + '</span>'}</div>
            <div class="app-name">{name}</div>
          </div>
        </div>
        <h1>{esc(a['tagline'])}</h1>
        <p class="lede">{esc(a['hero_sub'])}</p>
        <div class="cta-row" data-hero>{appstore_badge(slug)}<span class="price-note">{esc(a.get('price_note', ''))}</span></div>
        <div class="trust">
          <span>{svg("shield")} {T("No account", "Sans compte")}</span>
          <span>{svg("noeye")} {T("No tracking", "Sans pistage")}</span>
          <span>{svg("device")} {T("Data stays on your iPhone", "Données gardées sur votre iPhone")}</span>
        </div>
      </div>
      {visual}
    </div>
  </div>
</section>
{highlights}
{why_block(slug)}
{build_shots(slug)}
<section class="section band">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">{T("What it does", "Ce qu'elle fait")}</p><h2 class="reveal">{T("Everything you need, nothing you don't.", "L'essentiel, rien de superflu.")}</h2></div>
    <div class="bento">{features}</div>
  </div>
</section>

{templates_teaser(slug)}
{build_compare(slug)}
<section class="section{' band' if a.get('compare') else ''}">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">{T("How it works", "Comment ça marche")}</p><h2 class="reveal">{T("Three steps, then it's a habit.", "Trois étapes, puis c'est une habitude.")}</h2></div>
    <div class="steps">{steps}</div>
  </div>
</section>

<section class="section ink-band">
  <div class="wrap">
    <div class="privacy-grid">
      <div>
        <p class="eyebrow reveal">{T("Privacy", "Confidentialité")}</p>
        <h2 class="reveal" style="margin-top:12px;">{T(f"{name} keeps your data on your device.", f"{name} garde vos données sur votre appareil.")}</h2>
        <p class="reveal" style="margin-top:16px;max-width:46ch;">{T(f"No SuiteForge account. No analytics. No advertising trackers. Here is exactly what {name} can access, and why.", f"Pas de compte SuiteForge. Pas d'outil d'analyse. Pas de pisteur publicitaire. Voici exactement ce à quoi {name} peut accéder, et pourquoi.")}</p>
        <ul class="checks reveal">
          <li>{svg("check", "3")} {T("No ads, no analytics, no trackers", "Ni publicité, ni analyse, ni pisteur")}</li>
          <li>{svg("check", "3")} {T(*a.get("perm_check", ("Every permission is optional", "Chaque autorisation est facultative")))}</li>
          <li>{svg("check", "3")} {T("Nothing stored on our servers", "Rien n'est stocké sur nos serveurs")}</li>
        </ul>
        <p class="faint reveal" style="margin-top:26px;">{T("Full details in the", "Tous les détails dans la")} <a class="link" href="{page_path(("legal", slug, "privacy"))}">{T(f"{name} Privacy Policy", f"politique de confidentialité de {name}")}</a>.</p>
      </div>
      <div class="perm-list">{perms}</div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    <div class="section-head"><p class="eyebrow reveal">{T("Questions", "Questions")}</p><h2 class="reveal">{T("Frequently asked", "Questions fréquentes")}</h2></div>
    <div class="faq reveal">{faq_html(a['faq'])}</div>
  </div>
</section>
{guide_links(slug)}

<section class="section-sm" id="get">
  <div class="wrap">
    <div class="cta-card reveal">
      {icon_block(slug, 76)}
      <h2>{cta_title}</h2>
      <p>{cta_text}</p>
      <div style="display:flex;justify-content:center;">{appstore_badge(slug)}</div>
    </div>
  </div>
</section>
{more_apps(slug)}
</main>
{site_footer(slug)}
{getbar}
{scripts()}'''

# ---------------------------------------------------------------------------
# HOME PAGE
# ---------------------------------------------------------------------------
HOME_FAQ_EN = [
    ("Does SuiteForge collect my personal data?", "No. SuiteForge apps store everything on your device (some can also sync through your own private iCloud). There are no SuiteForge accounts, no analytics SDKs and no third-party trackers. The only data that leaves your device is the anonymous purchase information Apple and our subscription provider need to manage a subscription."),
    ("Do I need an account?", "No. SuiteForge apps work immediately on first launch: no sign-up, no email, no password."),
    ("What kinds of apps does SuiteForge make?", "Focused, single-purpose iPhone apps: Health & Wellness (intermittent fasting, morning routines, step tracking), Health & Fitness (Crescendo, a strength-training log, and Noctis, a snoring and breathing recorder), Productivity (KeepContact, a private personal CRM) and Education (Ježko, Serbian for children and adults). Each app does one thing well and runs on-device."),
    ("Are the apps free?", "Each app is free to download, with an optional subscription that unlocks advanced features; some also offer a one-time lifetime purchase. You can use the core of every app without paying."),
    ("Do you make apps for children?", "Yes: Ježko teaches Serbian to children who can read, and to their families. Like every SuiteForge app, it has no ads, no account and no tracking, and purchases and sharing outside the app sit behind a parental gate on a child profile."),
    ("How do I get help or suggest a feature?", f"Every app has a feedback option in its settings, or you can email {CONTACT} directly. We read everything."),
]

def purchase_note():
    """Who sees purchase data, app by app: StoreKit 2 apps check purchases on the device with Apple only;
    apps still embedding RevenueCat send it an anonymous purchase identifier (TD-025)."""
    # An app whose live version still embeds RevenueCat (revenuecat_until) stays in the legacy list.
    native = [APPS[s]["name"] for s in ORDER if APPS[s].get("storekit_native") and not APPS[s].get("revenuecat_until")]
    legacy = [APPS[s]["name"] for s in ORDER if not APPS[s].get("storekit_native") or APPS[s].get("revenuecat_until")]
    text = T(f"{and_list(native)} check purchases on your iPhone with Apple only.",
             f"{and_list(native)} vérifient les achats sur votre iPhone, avec Apple uniquement.")
    if legacy:
        text += T(f" {and_list(legacy)} still use a subscription provider, RevenueCat, which receives an anonymous purchase identifier, never linked to your content, until they switch to Apple-only purchases.",
                  f" {and_list(legacy)} passent encore par un prestataire d'abonnement, RevenueCat, qui reçoit un identifiant d'achat anonyme, jamais lié à votre contenu, jusqu'à leur passage aux achats gérés par Apple seul.")
    return text

def home_faq():
    faq = list(FR_HOME_FAQ if LANG == "fr" else HOME_FAQ_EN)
    q, a = faq[0]
    faq[0] = (q, a.split(T(" The only data", " Les seules données"))[0] + " " + purchase_note())
    return faq

def home_card(slug, layout, i):
    a = A(slug)
    soon = "" if released(slug) else f' <span class="tag-soon">{T("Coming soon", "Bientôt")}</span>'
    pills = ""
    if layout == "feature" and a.get("home_pills"):
        pills = '<div class="pill-list">' + "".join(f'<span class="pill">{esc(p)}</span>' for p in a["home_pills"]) + "</div>"
    label = T("New · ", "Nouveau · ") if layout == "feature" and not released(slug) else ""
    shot_html = ""
    if has(f"/{slug}/screenshots/hero-home.webp"):
        shot_html = f'<div class="app-card-shot" aria-hidden="true">{phone(slug, alt="")}</div>'
    return f'''<a class="app-card app-card--{layout} themed reveal" href="{page_path(("app", slug))}" style="{theme(a)}--d:{(i % 2) * .08:.2f}s">
        <div class="app-card-body">
          <div class="app-card-top">{icon_block(slug, 56 if layout != "feature" else 64)}<div><div class="app-card-cat">{label}{esc(a['category_label'])}</div><h3>{esc(a['name'])}{soon}</h3></div></div>
          <p class="app-card-text">{esc(a['home_blurb'])}</p>
          {pills}
          <span class="app-card-more">{T("Discover", "Découvrir")} {esc(a['name'])} {svg("arrow")}</span>
        </div>
        {shot_html}
      </a>'''

def build_home():
    key = "home"
    title = T("SuiteForge — Privacy-first iPhone apps for a calmer life", "SuiteForge : apps iPhone privées pour une vie plus sereine")
    desc = T("Privacy-first iPhone apps for health, sleep, habits and learning: FastClear, RoutineFlow, WalkQuest, Crescendo, KeepContact, Ježko and Noctis. No accounts.",
             "Apps iPhone respectueuses de la vie privée : santé, sommeil, habitudes. FastClear, RoutineFlow, WalkQuest, Crescendo, KeepContact, Ježko et Noctis. Sans compte.")
    canonical = page_url(key)
    # Banner above the title: the latest release (ANNOUNCE), else the next app to come.
    new = ANNOUNCE if ANNOUNCE in ORDER else next((s for s in ORDER if APPS[s].get("status") == "soon"), None)
    announce = ""
    if new:
        a = A(new)
        when = T(", now on the App Store", ", disponible sur l'App Store") if released(new) else T(", coming soon", ", bientôt disponible")
        announce = (f'''<a class="announce" href="{page_path(("app", new))}">{icon_img(new, 26, lazy=False)}<span><b>{T("New: ", "Nouveau : ")}{esc(a['name'])}</b> · '''
                    f'''{esc(a['category_label'])}{when}</span><span class="arrow" aria-hidden="true">→</span></a>''')
    # Hero fan: HOME_FAN first (left, centre, right without JS), then the other apps, which reveal.js turns in.
    fan_apps = HOME_FAN + [s for s in ORDER if s not in HOME_FAN]
    slots = ["fan-l", "fan-c", "fan-r"]
    fan = "".join(
        phone(s, alt=A(s).get("hero_shot_alt"), eager=True if k == 1 else "now" if k < 3 else False, cls=slots[k] if k < 3 else "fan-off",
              attrs=f' data-name="{esc(A(s)["name"])}" data-href="{page_path(("app", s))}"' + ("" if k < 3 else ' aria-hidden="true"'))
        for k, s in enumerate(fan_apps))
    centre = A(fan_apps[1])
    fan += (f'<a class="fan-label" href="{page_path(("app", fan_apps[1]))}" data-fan-label>'
            f'<span>{esc(centre["name"])}</span>{svg("arrow")}</a>')
    stack = "".join(icon_img(s, 34, lazy=False) for s in ORDER)
    cards = "".join(home_card(s, layout, i) for i, (s, layout) in enumerate(HOME_LAYOUT))

    jsonld = [
        org_jsonld(),
        {"@context": "https://schema.org", "@type": "WebSite", "@id": f"{DOMAIN}/#website", "name": "SuiteForge", "url": f"{DOMAIN}/", "publisher": {"@id": ORG_ID}, "inLanguage": LANGS},
        webpage_jsonld(key, title, ORG_ID),
        {"@context": "https://schema.org", "@type": "ItemList", "name": T("SuiteForge apps", "Apps SuiteForge"), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": page_url(("app", s)), "name": APPS[s]["name"]} for i, s in enumerate(ORDER)]},
        faq_jsonld(home_faq()),
    ]
    principles = [
        (T("One job, done well", "Une seule tâche, bien faite"), T("Each app solves one problem and stops there. No feature bloat, no endless settings, no feed.", "Chaque app résout un problème et s'arrête là. Pas de fonctions en trop, pas de réglages sans fin, pas de fil d'actualité.")),
        (T("Calm by design", "Le calme par conception"), T("No streak shaming, no red badges, no guilt. Miss a day and nothing breaks: you simply begin again.", "Pas de série qui culpabilise, pas de pastilles rouges, pas de remords. Un jour manqué ne casse rien : vous recommencez, simplement.")),
        (T("Fair, honest pricing", "Des prix justes et clairs"), T("Free to download, a useful free core, an optional subscription, and often a lifetime option. Never ads.", "Gratuit à télécharger, l'essentiel gratuit, un abonnement facultatif, et souvent une option à vie. Jamais de publicité.")),
    ]
    principles_html = "".join(
        f'<div class="card reveal" style="--d:{i * .08:.2f}s"><div class="feature-ico">{svg(ic, "1.8")}</div><h3 style="font-size:1.3rem;margin-bottom:8px;">{esc(t)}</h3><p class="muted" style="font-size:1rem;">{esc(d)}</p></div>'
        for i, ((t, d), ic) in enumerate(zip(principles, [
            '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3.2"/>',
            '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
            '<path d="M20 12V7l-8-4-8 4v5c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9z"/><path d="M9 12l2 2 4-4"/>'])))

    return f'''{head(title, desc, key, jsonld=jsonld, extra_head=f'<link rel="preload" as="image" href="{ver(shot(HOME_FAN[1], "hero-home.webp"))}" fetchpriority="high">', og_alt=T("SuiteForge: privacy-first iPhone apps", "SuiteForge : des apps iPhone respectueuses de la vie privée"))}
{site_header(key)}
<main id="main">
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        {announce}
        <h1 class="display">{T("Apps for a calmer, <em>quieter</em> life.", "Des apps pour une vie plus <em>sereine</em>.")}</h1>
        <p class="lede">{T("SuiteForge makes small, focused iPhone apps that help you take care of yourself: your health, your habits, your relationships, your family's language. Each one runs on your device. Nothing to sign up for. Nothing watching over your shoulder.",
                           "SuiteForge crée de petites apps iPhone concentrées sur l'essentiel, pour prendre soin de vous : votre santé, vos habitudes, vos relations, la langue de votre famille. Chacune fonctionne sur votre appareil. Aucune inscription. Personne pour regarder par-dessus votre épaule.")}</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="#apps">{T("Explore the apps", "Découvrir les apps")} {svg("arrow")}</a>
          <a class="btn btn-ghost" href="#privacy">{T("Why privacy-first", "Pourquoi la vie privée d'abord")}</a>
        </div>
        <div class="hero-proof"><span class="icon-stack">{stack}</span><span>{T(f"{len(ORDER)} apps · Made in France · Zero trackers", f"{len(ORDER)} apps · Conçues en France · Zéro pisteur")}</span></div>
      </div>
      <div class="fan" data-fan aria-label="{T("Screens from SuiteForge apps", "Écrans des apps SuiteForge")}">{fan}</div>
    </div>
  </div>
</section>

<section class="section band" id="apps">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">{T("The apps", "Les apps")}</p><h2 class="reveal">{T("Small tools for the things that matter.", "De petits outils pour ce qui compte.")}</h2><p class="lede reveal">{T("Health, habits, relationships, learning. Different corners of life, the same promise: your data stays yours.", "Santé, habitudes, relations, apprentissage. Des moments de vie différents, une même promesse : vos données restent les vôtres.")}</p></div>
    <div class="apps-grid">{cards}</div>
  </div>
</section>

<section class="section ink-band" id="privacy">
  <div class="wrap">
    <p class="eyebrow reveal">{T("Why privacy-first", "Pourquoi la vie privée d'abord")}</p>
    <h2 class="reveal" style="margin-top:12px;max-width:18ch;">{T("Your life is yours. Not a dataset.", "Votre vie vous appartient. Ce n'est pas un jeu de données.")}</h2>
    <div class="stats">
      <div class="stat reveal"><div class="num">0</div><h3>{T("Accounts", "Compte")}</h3><p>{T("No sign-up, no email, no password. There is no SuiteForge login because there is nothing for us to log in to.", "Pas d'inscription, pas d'e-mail, pas de mot de passe. Il n'y a pas de connexion SuiteForge parce qu'il n'y a rien à quoi se connecter.")}</p></div>
      <div class="stat reveal" style="--d:.08s"><div class="num">0</div><h3>{T("Trackers", "Pisteur")}</h3><p>{T("No analytics SDKs, no advertising IDs, no third-party trackers. We don't measure you because we don't need to.", "Pas d'outil d'analyse, pas d'identifiant publicitaire, pas de pisteur tiers. Nous ne vous mesurons pas, parce que nous n'en avons pas besoin.")}</p></div>
      <div class="stat reveal" style="--d:.16s"><div class="num">100 %</div><h3>{T("On your device", "Sur votre appareil")}</h3><p>{T("Your fasts, routines, steps, workouts, contacts and lessons live on your iPhone, or in your own private iCloud. Never on our servers.", "Vos jeûnes, routines, pas, séances, contacts et leçons vivent sur votre iPhone, ou dans votre propre iCloud privé. Jamais sur nos serveurs.")}</p></div>
    </div>
    <p class="faint reveal" style="margin-top:34px;max-width:72ch;">{purchase_note()} {T("Each app's privacy policy spells this out in plain language.", "La politique de confidentialité de chaque app l'explique en termes simples.")}</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">{T("How we build", "Notre façon de faire")}</p><h2 class="reveal">{T("Fewer features. More care.", "Moins de fonctions. Plus de soin.")}</h2></div>
    <div class="grid grid-3">{principles_html}</div>
    <p class="reveal" style="margin-top:28px;"><a class="btn btn-ghost" href="{page_path(("about",))}">{T("Why I make these apps", "Pourquoi je fais ces apps")} {svg("arrow")}</a></p>
  </div>
</section>

<section class="section" id="guides">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow reveal">Guides</p><h2 class="reveal">{T("Guides for real questions.", "Des guides pour de vraies questions.")}</h2></div>
    <div class="guide-grid">{guide_cards(GUIDES)}</div>
    <p class="reveal" style="margin-top:22px;"><a class="link" href="{page_path(("guides",))}">{T("All guides", "Tous les guides")} →</a></p>
  </div>
</section>

<section class="section band" id="faq">
  <div class="wrap narrow">
    <div class="section-head"><p class="eyebrow reveal">{T("Questions", "Questions")}</p><h2 class="reveal">{T("Good to know", "Bon à savoir")}</h2></div>
    <div class="faq reveal">{faq_html(home_faq())}</div>
  </div>
</section>
</main>
{site_footer()}
{scripts()}'''

# ---------------------------------------------------------------------------
# LEGAL PAGES
# ---------------------------------------------------------------------------
UPDATED = "29 May 2026"

def legal_page(slug, kind, title, desc, sections, intro=""):
    a = A(slug)
    key = ("legal", slug, kind)
    canonical = page_url(key)
    body = "".join(f"\n  <h2>{i}. {t}</h2>\n  {c}" for i, (t, c) in enumerate(sections, 1))
    # Without a landing yet (LEGAL_ONLY), the app's links point to the home page.
    landing = slug not in LEGAL_ONLY
    app_key = ("app", slug) if landing else "home"
    jsonld = [webpage_jsonld(key, f"{title} — {a['name']}", f"{page_url(('app', slug))}#app" if landing else None),
              crumbs_jsonld([("SuiteForge", page_url("home")), (a["name"], page_url(app_key)), (title, canonical)])]
    updated = human_date(a.get("updated", UPDATED))
    return f'''{head(f"{title} — {a['name']}", desc, key, body_style=theme(a), jsonld=jsonld, og=og_image(slug))}
{site_header(key, slug)}
<main class="legal" id="main">
  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d'Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><a href="{page_path(app_key)}">{esc(a['name'])}</a><span>/</span><span>{title}</span></nav>
  <h1>{title}</h1>
  <p class="updated">{esc(a['name'])} · {T(f"Last updated {updated}", f"Dernière mise à jour : {updated}")}</p>
  {intro}{body}

  <p style="margin-top:40px;"><a href="{page_path(app_key)}">← {T("Back to", "Retour à")} {esc(a['name'] if landing else "SuiteForge")}</a></p>
</main>
{site_footer(slug)}
{scripts()}'''

def build_privacy(slug):
    a = A(slug)
    name = esc(a["name"])
    mail = f'<a href="mailto:{CONTACT}">{CONTACT}</a>'
    if a.get("icloud_default_on"):
        short_storage = T(f"{name} stores your data on your device and, when iCloud sync is on (the default if you are signed in to iCloud), in your own private iCloud, which SuiteForge cannot access.",
                          f"{name} enregistre vos données sur votre appareil et, quand la synchro iCloud est active (c'est le cas d'office si vous êtes connecté à iCloud), dans votre propre iCloud privé, auquel SuiteForge n'a pas accès.")
        storage = T(f"Everything you create in {name} is stored locally on your device using Apple's on-device frameworks. When iCloud sync is on, which is the default if you are signed in to iCloud, this data is also kept in the private database of your own iCloud account (Apple's CloudKit), so you find it on your other devices signed in to the same Apple Account. SuiteForge cannot access it. You can turn sync off at any time in the app. We do not operate any server that stores your personal content.",
                    f"Tout ce que vous créez dans {name} est enregistré localement sur votre appareil, avec les outils d'Apple prévus à cet effet. Quand la synchro iCloud est active, ce qui est le cas d'office si vous êtes connecté à iCloud, ces données sont aussi gardées dans la base privée de votre propre compte iCloud (CloudKit d'Apple), pour les retrouver sur vos autres appareils connectés au même compte Apple. SuiteForge n'y a pas accès. Vous pouvez couper la synchro à tout moment dans l'app. Nous n'exploitons aucun serveur qui stocke votre contenu personnel.")
    elif a.get("icloud", True):
        short_storage = T(f"{name} stores your data on your device, optionally synced through your own private iCloud.",
                          f"{name} enregistre vos données sur votre appareil, avec une synchronisation facultative via votre propre iCloud privé.")
        storage = T(f"Everything you create in {name} is stored locally on your device using Apple's on-device frameworks. If you enable iCloud, this data may sync through your own private Apple iCloud account, which SuiteForge cannot access. We do not operate any server that stores your personal content.",
                    f"Tout ce que vous créez dans {name} est enregistré localement sur votre appareil, avec les outils d'Apple prévus à cet effet. Si vous activez iCloud, ces données peuvent se synchroniser via votre propre compte iCloud privé, auquel SuiteForge n'a pas accès. Nous n'exploitons aucun serveur qui stocke votre contenu personnel.")
    else:
        short_storage = T(f"{name} stores your data on your device only. It does not sync to any cloud.",
                          f"{name} enregistre vos données uniquement sur votre appareil. Elles ne sont synchronisées avec aucun cloud.")
        storage = T(f"Everything you create in {name} is stored locally on your device using Apple's on-device frameworks. {name} does not sync your data to iCloud or to any other cloud service, and we do not operate any server that stores your personal content.",
                    f"Tout ce que vous créez dans {name} est enregistré localement sur votre appareil, avec les outils d'Apple prévus à cet effet. {name} ne synchronise vos données ni avec iCloud ni avec aucun autre service en ligne, et nous n'exploitons aucun serveur qui stocke votre contenu personnel.")
        if slug == "keepcontact":
            storage += T(" If you create a backup or an export, it is a file you choose where to save; backups can be encrypted with a password only you know.",
                         " Si vous créez une sauvegarde ou un export, c'est un fichier que vous enregistrez où vous le souhaitez ; les sauvegardes peuvent être chiffrées avec un mot de passe connu de vous seul.")
    extra = "".join(f"\n  <h3>{esc(t)}</h3>\n  <p>{esc(d.format(name=a['name']))}</p>" for t, d in a.get("privacy_extra", []))
    perms = "".join(f"<h3>{esc(p)}</h3><p>{esc(d)}</p>" for p, d in a["permissions"])
    if a.get("kids"):
        icloud_kids = a.get("icloud", True)
        where_en = "on your devices and, with iCloud sync, in your private iCloud" if icloud_kids else "only on your device"
        where_fr = "sur vos appareils et, avec la synchro iCloud, dans votre iCloud privé" if icloud_kids else "uniquement sur votre appareil"
        children = T(
            f"<p>{name} is designed to be used by children together with their parents. We do not collect personal data from anyone, including children: "
            f"profile names, recordings and progress are stored {where_en} and are never sent to SuiteForge. {name} contains no advertising, "
            "no third-party analytics, no chat and no social features.</p>"
            "<p>On a child profile, purchases and sharing outside the app are protected by a parental gate. Purchases are made by the adult who "
            "holds the Apple Account; the purchase data described in section 4 relates to that account, not to the child. "
            f"If you have any question about your child's use of {name}, contact us at {mail}.</p>",
            f"<p>{name} est conçu pour être utilisé par les enfants avec leurs parents. Nous ne collectons de données personnelles sur personne, enfants compris : "
            f"les prénoms des profils, les enregistrements et les progrès sont stockés {where_fr} et ne sont jamais envoyés à SuiteForge. {name} ne contient "
            "ni publicité, ni outil d'analyse tiers, ni messagerie, ni fonction sociale.</p>"
            "<p>Sur un profil enfant, les achats et le partage hors de l'app sont protégés par un contrôle parental. Les achats sont effectués par l'adulte "
            "titulaire du compte Apple ; les données d'achat décrites à la section 4 concernent ce compte, et non l'enfant. "
            f"Pour toute question sur l'utilisation de {name} par votre enfant, écrivez-nous à {mail}.</p>")
    else:
        children = T(f"<p>{name} is not directed to children under 13, and we do not knowingly collect personal data from children.</p>",
                     f"<p>{name} ne s'adresse pas aux enfants de moins de 13 ans, et nous ne collectons pas sciemment de données personnelles concernant des enfants.</p>")
    lifetime = T(" and an optional one-time lifetime purchase", " et un achat unique à vie facultatif") if a.get("lifetime") else ""
    apple_pp = '<a href="https://www.apple.com/legal/privacy/" target="_blank" rel="noopener">' + T("Apple's Privacy Policy", "la politique de confidentialité d'Apple") + "</a>"
    rc_pp = '<a href="https://www.revenuecat.com/privacy" target="_blank" rel="noopener">' + T("RevenueCat's Privacy Policy", "celle de RevenueCat") + "</a>"
    if a.get("storekit_native"):
        purchases = T(
            f"<p>{name} offers an optional auto-renewing subscription{lifetime}. Purchases are processed entirely by Apple. {name} checks your purchases on your device with Apple's StoreKit framework and uses no third-party purchase service: no purchase information is sent to SuiteForge or to anyone other than Apple. See {apple_pp}.</p>",
            f"<p>{name} propose un abonnement facultatif à renouvellement automatique{lifetime}. Les achats sont entièrement traités par Apple. {name} vérifie vos achats sur votre appareil avec StoreKit, le cadre d'Apple, et ne fait appel à aucun service d'achat tiers : aucune information d'achat n'est envoyée à SuiteForge ni à quiconque d'autre qu'Apple. Voir {apple_pp}.</p>")
        leaves = T("Purchases are handled by Apple; nothing else leaves your device.",
                   "Les achats sont gérés par Apple ; rien d'autre ne quitte votre appareil.")
        if a.get("revenuecat_until"):
            v = a["revenuecat_until"]
            since = a["storekit_since"]
            purchases = purchases.replace(f"<p>{name} offers", f"<p>Since version {since}, {name} offers", 1).replace(
                f"<p>{name} propose", f"<p>Depuis la version {since}, {name} propose", 1)
            purchases += T(
                f"<p>Versions up to {v} use RevenueCat, Inc. as a service provider to deliver and restore purchases: an anonymous app-user identifier together with purchase and receipt information is processed by Apple and RevenueCat, is not linked to your personal content, and is never used for advertising or tracking. See {rc_pp}. Updating the app ends this processing; your subscription and purchases are kept, as they are held by Apple.</p>",
                f"<p>Les versions jusqu'à la {v} font appel à RevenueCat, Inc. comme prestataire pour délivrer et restaurer vos achats : un identifiant d'utilisateur anonyme, accompagné des informations d'achat et de reçu, est traité par Apple et RevenueCat ; il n'est pas lié à votre contenu personnel et n'est jamais utilisé pour la publicité ni le pistage. Voir la <a href=\"https://www.revenuecat.com/privacy\" target=\"_blank\" rel=\"noopener\">politique de confidentialité de RevenueCat</a>. Mettre à jour l'app met fin à ce traitement ; votre abonnement et vos achats sont conservés, car ils sont détenus par Apple.</p>")
            leaves = T(f"Purchases are handled by Apple; nothing else leaves your device (versions up to {v}: see section 4).",
                       f"Les achats sont gérés par Apple ; rien d'autre ne quitte votre appareil (versions jusqu'à la {v} : voir la section 4).")
    else:
        purchases = T(
            f"<p>{name} offers an optional auto-renewing subscription{lifetime}. Purchases are processed by Apple. To deliver and restore purchases across your devices, we use RevenueCat, Inc. as a service provider. For this purpose only, an anonymous app-user identifier together with purchase and receipt information is processed by Apple and RevenueCat. This information is not linked to your personal content in the app and is not used for advertising. See {apple_pp} and {rc_pp}.</p>",
            f"<p>{name} propose un abonnement facultatif à renouvellement automatique{lifetime}. Les achats sont traités par Apple. Pour délivrer et restaurer vos achats sur vos appareils, nous faisons appel à RevenueCat, Inc. comme prestataire. Pour cette seule finalité, un identifiant d'utilisateur anonyme, accompagné des informations d'achat et de reçu, est traité par Apple et RevenueCat. Ces informations ne sont pas liées à votre contenu personnel dans l'app et ne servent pas à la publicité. Voir {apple_pp} et {rc_pp}.</p>")
        leaves = T("The only information that leaves your device is the anonymous purchase data needed to manage an optional subscription.",
                   "Les seules informations qui quittent votre appareil sont les données d'achat anonymes nécessaires pour gérer un abonnement facultatif.")
    sections = [
        (T("Who we are", "Qui sommes-nous"), T(f"<p>{name} is an iPhone app published by {PUBLISHER} under the name SuiteForge, who is the data controller for the processing described below (see the <a href=\"{page_path(('notice',))}\">legal notice</a>). For any privacy question, contact us at {mail}.</p>",
                                                f"<p>{name} est une app iPhone éditée par {PUBLISHER}, sous le nom SuiteForge, responsable des traitements décrits ci-dessous (voir les <a href=\"{page_path(('notice',))}\">mentions légales</a>). Pour toute question sur la confidentialité, écrivez-nous à {mail}.</p>")),
        (T("Data stored on your device", "Données enregistrées sur votre appareil"), f"<p>{storage}</p>{extra}"),
        (T(f"Permissions {name} may request", f"Autorisations que {name} peut demander"),
         perms + T("<p>Each permission is optional, is requested only when relevant, and can be changed at any time in the iOS Settings app.</p>",
                   "<p>Chaque autorisation est facultative, n'est demandée qu'au moment utile et peut être modifiée à tout moment dans l'app Réglages d'iOS.</p>")),
        (T("Subscriptions and purchases", "Abonnements et achats"), purchases),
        (T("What we do not do", "Ce que nous ne faisons pas"), T(
            "<ul><li>We do not require or create an account.</li><li>We do not use third-party analytics or advertising SDKs.</li><li>We do not track you across apps or websites.</li><li>We do not sell, rent or trade your personal data.</li></ul>",
            "<ul><li>Nous n'exigeons et ne créons aucun compte.</li><li>Nous n'utilisons aucun outil d'analyse ni aucun kit publicitaire tiers.</li><li>Nous ne vous suivons pas d'une app ou d'un site à l'autre.</li><li>Nous ne vendons, ne louons ni n'échangeons vos données personnelles.</li></ul>")),
        (T("Your rights", "Vos droits"), T(
            f"<p>Because your content is stored on your own device, you remain in control of it at all times: you can edit or delete it within the app, and removing the app removes its local data. As {name} is published from France, the EU General Data Protection Regulation (GDPR) applies to the limited purchase-related processing described above; you may exercise your applicable rights of access, rectification, erasure and objection by contacting {mail}.</p>",
            f"<p>Votre contenu étant enregistré sur votre propre appareil, vous en gardez le contrôle à tout moment : vous pouvez le modifier ou le supprimer dans l'app, et supprimer l'app efface ses données locales. {name} étant éditée depuis la France, le Règlement général sur la protection des données (RGPD) s'applique au traitement limité lié aux achats décrit ci-dessus ; vous pouvez exercer vos droits d'accès, de rectification, d'effacement et d'opposition en écrivant à {mail}. Vous pouvez aussi introduire une réclamation auprès de la CNIL.</p>")),
        (T("Children", "Enfants"), children),
        (T("Changes to this policy", "Modifications de cette politique"), T(
            "<p>We may update this policy as the app evolves. Material changes will be reflected here with a new \"last updated\" date.</p>",
            "<p>Nous pouvons mettre à jour cette politique à mesure que l'app évolue. Toute modification importante figurera ici, avec une nouvelle date de mise à jour.</p>")),
        ("Contact", T(f"<p>Questions about this policy? Email {mail}.</p>", f"<p>Une question sur cette politique ? Écrivez à {mail}.</p>")),
    ]
    intro = T(f'<div class="callout"><p><strong>The short version.</strong> {short_storage} There is no {name} account. We do not use analytics or advertising trackers, and we never sell your data. {leaves}</p></div>',
              f'<div class="callout"><p><strong>En bref.</strong> {short_storage} Il n\'y a pas de compte {name}. Nous n\'utilisons ni outil d\'analyse ni pisteur publicitaire, et nous ne vendons jamais vos données. {leaves}</p></div>')
    return legal_page(slug, "privacy", T("Privacy Policy", "Politique de confidentialité"),
                      T(f"How {a['name']} handles your data. Short version: it stays on your device. No accounts, no tracking.",
                        f"Comment {a['name']} traite vos données. En bref : elles restent sur votre appareil. Sans compte, sans pistage."), sections, intro)

def build_terms(slug):
    a = A(slug)
    name = esc(a["name"])
    lifetime = T(" A one-time lifetime purchase is also available: it is charged once, does not renew, and unlocks the same features for as long as the app is offered.",
                 " Un achat unique à vie est aussi proposé : il est facturé une seule fois, ne se renouvelle pas et débloque les mêmes fonctions tant que l'app est proposée.") if a.get("lifetime") else ""
    if a.get("family_sharing") == "subscriptions":
        family = T(" Subscriptions can be shared with your family through Apple's Family Sharing; the lifetime purchase cannot.", " Les abonnements peuvent être partagés avec votre famille grâce au Partage familial d'Apple ; l'achat à vie ne le peut pas.")
    elif a.get("family_sharing"):
        family = T(" Purchases can be shared with your family through Apple's Family Sharing.", " Les achats peuvent être partagés avec votre famille grâce au Partage familial d'Apple.")
    else:
        family = ""
    trial = T(" If a free trial is offered and you do not cancel at least 24 hours before it ends, the subscription starts automatically at the price shown.",
              " Si un essai gratuit est proposé et que vous ne l'annulez pas au moins 24 heures avant sa fin, l'abonnement démarre automatiquement au prix indiqué.")
    sections = [
        (T("Acceptance", "Acceptation"), T(f"<p>By downloading or using {name} (\"the app\"), you agree to these Terms of Use. If you do not agree, please do not use the app. The app is published by {PUBLISHER} under the name SuiteForge (\"we\").</p>",
                                          f"<p>En téléchargeant ou en utilisant {name} (« l'app »), vous acceptez les présentes conditions d'utilisation. Si vous ne les acceptez pas, merci de ne pas utiliser l'app. L'app est éditée par {PUBLISHER}, sous le nom SuiteForge (« nous »).</p>")),
        (T("Licence", "Licence"), T(f"<p>We grant you a personal, non-transferable, non-exclusive licence to use {name} on Apple devices that you own or control, in accordance with the Apple Media Services Terms and these Terms.</p>",
                                    f"<p>Nous vous accordons une licence personnelle, non transférable et non exclusive pour utiliser {name} sur les appareils Apple dont vous êtes propriétaire ou que vous contrôlez, conformément aux Conditions générales des services multimédias d'Apple et aux présentes conditions.</p>")),
        (T("Subscriptions", "Abonnements"), T(
            f"<p>{name} is free to download and includes optional auto-renewing subscriptions. Payment is charged to your Apple Account at confirmation of purchase. A subscription renews automatically unless cancelled at least 24 hours before the end of the current period. You can manage or cancel your subscription in your Apple Account settings. Prices are shown in the app before purchase and may vary by region.{trial}{lifetime}{family}</p>",
            f"<p>{name} est gratuite à télécharger et propose des abonnements facultatifs à renouvellement automatique. Le paiement est débité de votre compte Apple à la confirmation de l'achat. Un abonnement se renouvelle automatiquement, sauf résiliation au moins 24 heures avant la fin de la période en cours. Vous pouvez gérer ou résilier votre abonnement dans les réglages de votre compte Apple. Les prix sont affichés dans l'app avant l'achat et peuvent varier selon les pays.{trial}{lifetime}{family}</p>")),
    ]
    if a["schema_category"] == "HealthApplication":
        sections.append((T("Not medical advice", "Pas un avis médical"), T(
            f"<p>{name} is provided for general informational and wellness purposes only. It is not a medical device and does not provide medical advice, diagnosis or treatment. Always consult a qualified healthcare professional before making changes to your diet, fasting, exercise or health routine, and especially if you are pregnant, nursing, under 18, or have any medical condition. Never disregard professional medical advice because of something in this app.</p>",
            f"<p>{name} est proposée à titre d'information générale et de bien-être uniquement. Ce n'est pas un dispositif médical et elle ne fournit ni avis médical, ni diagnostic, ni traitement. Consultez toujours un professionnel de santé qualifié avant de modifier votre alimentation, votre jeûne, votre activité physique ou vos habitudes de santé, en particulier si vous êtes enceinte, si vous allaitez, si vous avez moins de 18 ans ou si vous avez un problème de santé. Ne négligez jamais un avis médical à cause d'un contenu de cette app.</p>")))
    if a.get("kids"):
        sections.append((T("Use by children", "Utilisation par les enfants"), T(
            f"<p>{name} is designed for children to use with the involvement of a parent or guardian, who accepts these Terms on their behalf. Purchases must be made by an adult; on a child profile, purchases and sharing outside the app are protected by a parental gate.</p>",
            f"<p>{name} est conçu pour être utilisé par les enfants avec l'accompagnement d'un parent ou d'un tuteur, qui accepte les présentes conditions en leur nom. Les achats doivent être effectués par un adulte ; sur un profil enfant, les achats et le partage hors de l'app sont protégés par un contrôle parental.</p>")))
        sections.append((T("Educational content", "Contenu pédagogique"), T(
            f"<p>{name} is a learning aid. We take care to make its content accurate and suitable for children, but we do not guarantee any particular level of language proficiency. Voices in the app may be synthesised.</p>",
            f"<p>{name} est une aide à l'apprentissage. Nous veillons à ce que son contenu soit exact et adapté aux enfants, mais nous ne garantissons pas l'atteinte d'un niveau de langue particulier. Les voix de l'app peuvent être des voix de synthèse.</p>")))
    sections += [
        (T("Acceptable use", "Utilisation autorisée"), T("<p>You agree to use the app only for lawful purposes and not to attempt to disrupt, reverse-engineer or misuse it beyond what applicable law permits.</p>",
                                                         "<p>Vous vous engagez à n'utiliser l'app qu'à des fins licites et à ne pas tenter de la perturber, de la décompiler ou de la détourner au-delà de ce que permet la loi applicable.</p>")),
        (T("Intellectual property", "Propriété intellectuelle"), T(
            f"<p>The app, its design, its stories, characters, illustrations and audio, and the SuiteForge and {name} names and logos are the property of {PUBLISHER} and are protected by intellectual-property law. The content you create within the app belongs to you.</p>",
            f"<p>L'app, son design, ses histoires, personnages, illustrations et sons, ainsi que les noms et logos SuiteForge et {name}, sont la propriété de {PUBLISHER} et sont protégés par le droit de la propriété intellectuelle. Le contenu que vous créez dans l'app vous appartient.</p>")),
        (T("Disclaimer and limitation of liability", "Garantie et limitation de responsabilité"), T(
            "<p>The app is provided \"as is\" and \"as available\" without warranties of any kind, to the fullest extent permitted by law. We are not liable for any indirect or consequential loss arising from your use of the app. Nothing in these Terms limits liability that cannot be limited under applicable law.</p>",
            "<p>Dans toute la mesure permise par la loi, l'app est fournie « en l'état » et « selon sa disponibilité », sans garantie d'aucune sorte. Nous ne sommes pas responsables des dommages indirects résultant de votre utilisation de l'app. Rien dans les présentes conditions ne limite une responsabilité qui ne peut pas l'être en vertu de la loi applicable, ni les garanties légales dont vous bénéficiez en tant que consommateur.</p>")),
        (T("Governing law", "Droit applicable"), T("<p>These Terms are governed by French law. Mandatory consumer-protection rules of your country of residence continue to apply.</p>",
                                                    "<p>Les présentes conditions sont régies par le droit français. Les règles impératives de protection des consommateurs de votre pays de résidence continuent de s'appliquer.</p>")),
        ("Contact", T(f'<p>Questions about these Terms? Email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>',
                      f'<p>Une question sur ces conditions ? Écrivez à <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>')),
    ]
    return legal_page(slug, "terms", T("Terms of Use", "Conditions d'utilisation"),
                      T(f"The terms that apply when you use {a['name']}.", f"Les conditions qui s'appliquent quand vous utilisez {a['name']}."), sections)

def build_notice():
    """Legal notice (mentions légales, LCEN art. 6-III): publisher, publication director, host."""
    key = ("notice",)
    title = T("Legal notice", "Mentions légales")
    addr = "<br>".join(ADDRESS)
    mail = f'<a href="mailto:{CONTACT}">{CONTACT}</a>'
    sections = [
        (T("Publisher", "Éditeur"), T(
            f"<p>This website and the SuiteForge apps are published by <strong>{PUBLISHER}</strong>, an individual, under the trade name SuiteForge.</p><p>{addr}<br>Email: {mail}</p>",
            f"<p>Ce site et les apps SuiteForge sont édités par <strong>{PUBLISHER}</strong>, personne physique, sous le nom commercial SuiteForge.</p><p>{addr}<br>E-mail : {mail}</p>")),
        (T("Publication director", "Directeur de la publication"), f"<p>{PUBLISHER}</p>"),
        (T("Hosting", "Hébergement"), T(
            "<p>GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States. <a href=\"https://github.com\" target=\"_blank\" rel=\"noopener\">github.com</a></p>",
            "<p>GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. <a href=\"https://github.com\" target=\"_blank\" rel=\"noopener\">github.com</a></p>")),
        (T("Personal data and cookies", "Données personnelles et cookies"), T(
            "<p>This website sets no cookies and uses no analytics or advertising tools; its fonts are served from this site. Like any web host, GitHub may process technical connection data (such as IP addresses) to deliver the pages and keep them secure. How each app handles your data is explained in its own privacy policy.</p>",
            "<p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience ni de publicité ; ses polices sont servies par le site lui-même. Comme tout hébergeur, GitHub peut traiter des données techniques de connexion (adresse IP, par exemple) pour afficher les pages et en assurer la sécurité. Le traitement des données par chaque app est décrit dans sa propre politique de confidentialité.</p>")),
        (T("Intellectual property", "Propriété intellectuelle"), T(
            f"<p>The content of this website (texts, images, logos, app icons and screenshots) belongs to {PUBLISHER} unless stated otherwise, and may not be reproduced without permission. Apple, the Apple logo, iPhone and App Store are trademarks of Apple Inc. Other app names mentioned in comparisons are trademarks of their respective owners.</p>",
            f"<p>Le contenu de ce site (textes, images, logos, icônes et captures d'écran des apps) appartient à {PUBLISHER}, sauf mention contraire, et ne peut être reproduit sans autorisation. Apple, le logo Apple, iPhone et App Store sont des marques d'Apple Inc. Les noms d'autres apps cités dans les comparatifs sont des marques de leurs propriétaires respectifs.</p>")),
        ("Contact", T(f"<p>For any question about this website or the apps: {mail}.</p>", f"<p>Pour toute question sur ce site ou sur les apps : {mail}.</p>")),
    ]
    body = "".join(f"\n  <h2>{t}</h2>\n  {c}" for t, c in sections)
    jsonld = [webpage_jsonld(key, f"{title} — SuiteForge", ORG_ID),
              crumbs_jsonld([("SuiteForge", page_url("home")), (title, page_url(key))])]
    return f'''{head(f"{title} — SuiteForge", T("Legal notice of suiteforge.app: publisher, publication director and host.", "Mentions légales de suiteforge.app : éditeur, directeur de la publication et hébergeur."), key, jsonld=jsonld)}
{site_header(key)}
<main class="legal" id="main">
  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d'Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><span>{title}</span></nav>
  <h1>{title}</h1>
  <p class="updated">suiteforge.app</p>
  {body}
</main>
{site_footer()}
{scripts()}'''

# ---------------------------------------------------------------------------
# WHY SUITEFORGE (about page) and the "why I made it" block of each landing.
# Only facts Nicolas has made public himself (LinkedIn) or asked for here. Never his sister's story
# unless he asks for it.
# ---------------------------------------------------------------------------
# His LinkedIn profile: shown on the about page, in the footer and in the Organization/Person data once set.
FOUNDER_LINKEDIN = "https://www.linkedin.com/in/nicolas-dojcilovic-8a957895/"
FOUNDER_PHOTO = "/assets/nicolas.webp"          # 480 px square, no metadata; nicolas-160.webp for small sizes
FOUNDER_ID = f"{DOMAIN}/#founder"

def founder_jsonld():
    d = {"@context": "https://schema.org", "@type": "Person", "@id": FOUNDER_ID, "name": PUBLISHER,
         "url": page_url(("about",)), "worksFor": {"@id": ORG_ID}, "image": DOMAIN + FOUNDER_PHOTO,
         "jobTitle": T("Founder of SuiteForge, iPhone app maker", "Fondateur de SuiteForge, créateur d'apps iPhone"),
         "homeLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": "Garches", "addressCountry": "FR"}}}
    if FOUNDER_LINKEDIN:
        d["sameAs"] = [FOUNDER_LINKEDIN]
    return d

# Where each app comes from, in his words (first person). Apps without a lived story have none.
WHY = {
    "jezko": ("My daughter is 10. She understands Serbian when her grandparents speak, but she doesn't dare answer. I didn't find an app made for her, so I made Ježko: one story, one hedgehog, ten minutes a day.",
              "Ma fille a 10 ans. Elle comprend le serbe quand ses grands-parents lui parlent, mais elle n'ose pas répondre. Je n'ai pas trouvé d'app faite pour elle, alors j'ai fait Ježko : une histoire, un hérisson, dix minutes par jour."),
    "walkquest": ("I've never seen myself as sporty, but I try to stay active: when I stop moving, my back lets me know in the morning. My floor is 5,000 steps a day. WalkQuest gives those steps somewhere to go.",
                  "Je ne me suis jamais vu comme un grand sportif, mais j'essaie de rester actif : quand je bouge moins, mon dos me le rappelle au réveil. Mon plancher, c'est 5 000 pas par jour. WalkQuest donne une destination à ces pas."),
    "crescendo": ("I go to the gym at least three times a week, in short 30-minute sessions. Crescendo started as my own lifting log: I wanted it to tell me what to put on the bar, and why.",
                  "Je vais à la salle au moins trois fois par semaine, pour des séances courtes de 30 minutes. Crescendo est né de mon propre carnet de musculation : je voulais qu'il me dise quelle charge mettre, et pourquoi."),
    "routineflow": ("I use RoutineFlow every morning. It walks me through my routine and keeps my phone out of the way until I'm done.",
                    "J'utilise RoutineFlow tous les matins. Elle me guide dans ma routine et tient mon téléphone à l'écart jusqu'à la fin."),
}

def why_block(slug):
    """Short first-person block on a landing: why this app exists. Empty for apps without a lived story."""
    if slug not in WHY:
        return ""
    name = APPS[slug]["name"]
    return (f'<section class="section-sm"><div class="wrap"><figure class="why reveal">'
            f'<p class="eyebrow">{T(f"Why I made {name}", f"Pourquoi j’ai fait {name}")}</p>'
            f'<blockquote><p>{esc(T(*WHY[slug]))}</p></blockquote>'
            f'<figcaption><img src="{ver("/assets/nicolas-160.webp")}" alt="" width="40" height="40" loading="lazy" decoding="async">'
            f'<span>{esc(PUBLISHER)}, {T("who makes SuiteForge", "qui fait SuiteForge")} · '
            f'<a href="{page_path(("about",))}">{T("Why I make these apps", "Pourquoi je fais ces apps")}</a></span></figcaption>'
            f'</figure></div></section>')

def build_about():
    key = ("about",)
    title = T("Why SuiteForge", "Pourquoi SuiteForge")
    mail = f'<a href="mailto:{CONTACT}">{CONTACT}</a>'
    linkedin = (f' {T("or on", "ou sur")} <a href="{FOUNDER_LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a>') if FOUNDER_LINKEDIN else ""
    colon = " :" if LANG == "fr" else ":"
    stories = "".join(f'<li><a href="{page_path(("app", s))}"><strong>{esc(APPS[s]["name"])}</strong></a>{colon} {esc(T(*WHY[s]))}</li>'
                      for s in ORDER if s in WHY)
    others = and_list([APPS[s]["name"] for s in ORDER if s not in WHY])
    sections = [
        (T("Who's behind SuiteForge", "Qui est derrière SuiteForge"), T(
            f"<p>SuiteForge is me, {PUBLISHER}. I live near Paris, I'm Franco-Serbian, and I spent 25 years in banking before I started making iPhone apps. I'm not a developer by training: I learned by building.</p>",
            f"<p>SuiteForge, c'est moi, {PUBLISHER}. J'habite près de Paris, je suis franco-serbe, et j'ai passé 25 ans dans la banque avant de créer des apps iPhone. Je ne suis pas développeur de formation : j'ai appris en construisant.</p>")),
        (T("Why I make apps", "Pourquoi je fais des apps"), T(
            "<p>To create, to have fun and to learn, while being useful. A few years ago I decided to stop putting barriers in my own way. I passed the motorcycle licence I had dreamed of since I was a child, then explored one field after another: real estate, personal finance, personal development, health, and making apps. It woke my brain up, and I love it.</p><p>You can make and learn a lot of things at any age. Each app is my way of doing that, and of being useful to someone along the way.</p>",
            "<p>Pour créer, m'amuser et apprendre, tout en étant utile. Il y a quelques années, j'ai décidé de ne plus me mettre de barrières. J'ai passé le permis moto dont je rêvais depuis l'enfance, puis j'ai exploré un domaine après l'autre : l'immobilier, les finances personnelles, le développement personnel, la santé, et la création d'apps. Ça m'a réveillé le cerveau, et j'adore ça.</p><p>On peut faire et apprendre beaucoup de choses à tout âge. Chaque app est ma façon de le faire, et d'être utile à quelqu'un au passage.</p>")),
        (T("Apps born from real life", "Des apps nées de la vraie vie"), T(
            f"<p>I make the apps I need, for me and my family, then I make them good enough for everyone.</p><ul>{stories}</ul><p>{esc(others)} follow the same rule: one need, one app, nothing more.</p>",
            f"<p>Je fais les apps dont j'ai besoin, pour moi et ma famille, puis je les rends assez bonnes pour tout le monde.</p><ul>{stories}</ul><p>{esc(others)} suivent la même règle : un besoin, une app, rien de plus.</p>")),
        (T("What I promise", "Ce que je promets"), T(
            f"<p>I make apps I'd want my own family to use. So there is no account, no ads and no tracker, and your data stays on your device or in your own iCloud. Each app's privacy policy says exactly what happens, in plain language. <a href=\"{page_path('home')}#privacy\">How SuiteForge handles your data</a>.</p>",
            f"<p>Je fais des apps que je voudrais voir utilisées par ma propre famille. Donc pas de compte, pas de publicité, pas de pisteur, et vos données restent sur votre appareil ou dans votre propre iCloud. La politique de confidentialité de chaque app dit exactement ce qui se passe, en clair. <a href=\"{page_path('home')}#privacy\">Comment SuiteForge traite vos données</a>.</p>")),
        (T("Talk to me", "Me parler"), T(
            f"<p>A bug, an idea, a question: I read every message, at {mail}{linkedin}.</p>",
            f"<p>Un bug, une idée, une question : je lis chaque message, à {mail}{linkedin}.</p>")),
    ]
    body = "".join(f"\n  <h2>{t}</h2>\n  {c}" for t, c in sections)
    page = webpage_jsonld(key, f"{title} — SuiteForge", FOUNDER_ID)
    page["@type"] = "AboutPage"
    page["mainEntity"] = {"@id": FOUNDER_ID}
    jsonld = [page, founder_jsonld(), crumbs_jsonld([("SuiteForge", page_url("home")), (title, page_url(key))])]
    h1 = T("I make apps to create, learn and be useful.", "Je fais des apps pour créer, apprendre et être utile.")
    desc = T(f"Why SuiteForge exists: {PUBLISHER}, Franco-Serbian, 25 years in banking, makes privacy-first iPhone apps born from his own life, to create, learn and be useful.",
             f"Pourquoi SuiteForge existe : {PUBLISHER}, franco-serbe, 25 ans de banque, crée des apps iPhone privées nées de sa propre vie, pour créer, apprendre et être utile.")
    return (f'{head(f"{title} — SuiteForge", desc, key, jsonld=jsonld)}\n{site_header(key)}\n'
            f'<main class="legal" id="main">\n'
            f'  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d’Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><span>{title}</span></nav>\n'
            f'  <p class="eyebrow">{title}</p>\n  <h1>{h1}</h1>\n'
            f'  <div class="byline"><img src="{ver("/assets/nicolas-160.webp")}" alt="{esc(PUBLISHER)}" width="72" height="72" fetchpriority="high">'
            f'<div><strong>{esc(PUBLISHER)}</strong><span>{T("Founder of SuiteForge · Garches, France", "Fondateur de SuiteForge · Garches, France")}</span>'
            + (f'<a href="{FOUNDER_LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a>' if FOUNDER_LINKEDIN else "")
            + f'</div></div>\n  {body}\n</main>\n'
            f'{site_footer()}\n{scripts()}')


# ---------------------------------------------------------------------------
# GUIDES (guides.py): long-form answers to real questions, signed by Nicolas.
# ---------------------------------------------------------------------------
GUIDE_BY_ID = {g["id"]: g for g in GUIDES}

def guide_text(g):
    return g["fr"] if LANG == "fr" else g["en"]

def guides_for(slug):
    return [g for g in GUIDES if g["app"] == slug]

def guide_links(slug):
    """Short block on a landing that points to its guides."""
    gs = guides_for(slug)
    if not gs or LANG == "de":   # guides exist in English and French only
        return ""
    items = "".join(f'<li><a href="{page_path(("guide", g["id"]))}">{esc(guide_text(g)["title"])}</a> <span class="faint">· {esc(guide_text(g)["desc"])}</span></li>' for g in gs)
    return (f'<section class="section-sm"><div class="wrap narrow"><div class="guide-links reveal">'
            f'<p class="eyebrow">{"Guides" if len(gs) > 1 else "Guide"}</p><ul>{items}</ul></div></div></section>')

def build_guide(gid):
    g = GUIDE_BY_ID[gid]
    t = guide_text(g)
    key = ("guide", gid)
    app = A(g["app"])
    published = human_date(g["published"])
    body = "".join(f"\n  <h2>{esc(h)}</h2>\n  {c}" for h, c in t["sections"])
    faq = "".join(f"\n  <h3>{esc(q)}</h3>\n  <p>{esc(a)}</p>" for q, a in t["faq"])
    sources = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(n)}</a></li>' for n, u in g["sources"])
    article = {"@context": "https://schema.org", "@type": "Article", "@id": f"{page_url(key)}#article",
               "headline": t["title"], "description": t["desc"], "inLanguage": LANG,
               "mainEntityOfPage": page_url(key), "image": og_image(g["app"]),
               "datePublished": iso(g["published"]), "dateModified": MODIFIED,
               "author": {"@id": FOUNDER_ID}, "publisher": {"@id": ORG_ID},
               "about": {"@id": f"{page_url(('app', g['app']))}#app"},
               "citation": [u for _, u in g["sources"]]}
    jsonld = [article, founder_jsonld(), faq_jsonld(t["faq"]),
              crumbs_jsonld([("SuiteForge", page_url("home")), ("Guides", page_url(("guides",))), (t["title"], page_url(key))])]
    return (f'{head(t["seo_title"], t["desc"], key, body_style=theme(app), jsonld=jsonld, og=og_image(g["app"]))}\n{site_header(key, g["app"])}\n'
            f'<main class="legal guide" id="main">\n'
            f'  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d’Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span>'
            f'<a href="{page_path(("guides",))}">Guides</a><span>/</span><span>{esc(app["name"])}</span></nav>\n'
            f'  <p class="eyebrow">{T("Guide", "Guide")}</p>\n  <h1>{esc(t["title"])}</h1>\n'
            f'  <div class="byline"><img src="{ver("/assets/nicolas-160.webp")}" alt="{esc(PUBLISHER)}" width="72" height="72">'
            f'<div><strong><a href="{page_path(("about",))}">{esc(PUBLISHER)}</a></strong>'
            f'<span>{T(f"Published on {published}", f"Publié le {published}")}</span></div></div>\n'
            f'  <p class="lede">{esc(t["lede"])}</p>\n  {body}\n'
            f'  <h2>{esc(t["faq_title"])}</h2>{faq}\n'
            f'  <h2>{T("Sources", "Sources")}</h2>\n  <ul class="sources">{sources}</ul>\n'
            f'  <p class="guide-cta"><a class="btn btn-primary" href="{page_path(("app", g["app"]))}">{T(f"Discover {app['name']}", f"Découvrir {app['name']}")} {svg("arrow")}</a></p>\n'
            f'</main>\n{site_footer(g["app"])}\n{scripts()}')


def guide_cards(gs):
    return "".join(
        f'<a class="guide-card reveal" href="{page_path(("guide", g["id"]))}" style="{theme(A(g["app"]))}">'
        f'<span class="guide-app">{icon_img(g["app"], 24)}{esc(APPS[g["app"]]["name"])}</span>'
        f'<h3>{esc(guide_text(g)["title"])}</h3><p>{esc(guide_text(g)["desc"])}</p>'
        f'<span class="guide-more">{T("Read the guide", "Lire le guide")} {svg("arrow")}</span></a>'
        for g in gs)

def build_guides_index():
    key = ("guides",)
    title = T("Guides", "Guides")
    h1 = T("Guides for real questions.", "Des guides pour de vraies questions.")
    lede = T("Practical answers, sourced and dated, to the questions behind each app. Written by Nicolas, who makes SuiteForge.",
             "Des réponses pratiques, sourcées et datées, aux questions derrière chaque app. Écrites par Nicolas, qui fait SuiteForge.")
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": title,
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": page_url(("guide", g["id"])), "name": guide_text(g)["title"]}
                                 for i, g in enumerate(GUIDES)]}
    page = webpage_jsonld(key, f"{title} — SuiteForge", ORG_ID)
    page["@type"] = "CollectionPage"
    jsonld = [page, items, crumbs_jsonld([("SuiteForge", page_url("home")), (title, page_url(key))])]
    desc = T("SuiteForge guides: teach your child Serbian, double progression at the gym, and more. Practical, sourced answers by the maker of the apps.",
             "Les guides SuiteForge : apprendre le serbe à son enfant, la double progression en musculation, et d'autres. Des réponses pratiques et sourcées.")
    return (f'{head(f"{title} — SuiteForge", desc, key, jsonld=jsonld)}\n{site_header(key)}\n'
            f'<main id="main" class="section"><div class="wrap">\n'
            f'  <div class="section-head"><p class="eyebrow">{title}</p><h1 class="display" style="font-size:clamp(2.4rem,5vw,3.6rem);margin-top:14px;">{h1}</h1>'
            f'<p class="lede">{lede}</p></div>\n'
            f'  <div class="guide-grid">{guide_cards(GUIDES)}</div>\n'
            f'</div></main>\n{site_footer()}\n{scripts()}')


def build_404():
    """GitHub Pages serves /404.html for any unknown URL (with a 404 status). Bilingual, English first."""
    return f'''{head("Page not found — SuiteForge", "This page doesn't exist. Find SuiteForge's privacy-first iPhone apps here.", "home", robots="noindex, follow")}
{site_header("home")}
<main id="main" class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Error 404 · Erreur 404</p>
      <h1 class="display" style="font-size:clamp(2.4rem,5vw,3.6rem);margin-top:14px;">This page wandered off.</h1>
      <p class="lede">The link may be old or mistyped. Here is where everything lives now.</p>
      <p class="lede" lang="fr" style="margin-top:6px;">Cette page s'est égarée. Le lien est peut-être ancien ou mal saisi&nbsp;: <a class="link" href="/fr/">voir le site en français</a>.</p>
      <div class="hero-cta"><a class="btn btn-primary" href="/">Back to SuiteForge {svg("arrow")}</a></div>
    </div>
    <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;">{app_tiles(reveal=False)}</div>
  </div>
</main>
{site_footer()}
{scripts()}'''

# ---------------------------------------------------------------------------
# WALKQUEST JOURNEYS — one page per journey, the target of the app's share link
# (https://suiteforge.app/[fr/]walkquest/v/<id>/, opened in the app as a universal link).
# Data: walkquest/journeys.json, copied from the Xcode project by sync_walkquest_journeys.py.
# ---------------------------------------------------------------------------
with open(os.path.join(ROOT, "walkquest", "journeys.json"), encoding="utf-8") as _f:
    JOURNEYS = {j["id"]: j for j in json.load(_f)}

APPLE_TEAM_APP_ID = "5CADUTAX9N.com.suiteforge.WalkQuest"
STRIDE_KM = 0.000762  # the app's average step length (76.2 cm)

def haversine_km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(min(1, math.sqrt(h)))

def journey_km(j):
    """Cumulative distance at each point, as computed in the app."""
    out = [0.0]
    for a, b in zip(j["points"], j["points"][1:]):
        out.append(out[-1] + haversine_km(a, b))
    return out

def number(value, decimals=0):
    """1,234.5 in English, 1 234,5 in French (narrow no-break space)."""
    text = f"{value:,.{decimals}f}"
    return text.replace(",", " ").replace(".", ",") if LANG == "fr" else text

def journey_svg(j, w=640, h=360, inset=34):
    """Route drawn like the app's vignettes: terrain, green path, stops, orange arrival."""
    pts = j["points"]
    mean_lat = sum(p[0] for p in pts) / len(pts)
    xs = [p[1] * math.cos(math.radians(mean_lat)) for p in pts]
    ys = [-p[0] for p in pts]
    sw, sh = max(max(xs) - min(xs), 1e-9), max(max(ys) - min(ys), 1e-9)
    scale = min((w - 2 * inset) / sw, (h - 2 * inset) / sh)
    ox = inset + ((w - 2 * inset) - sw * scale) / 2
    oy = inset + ((h - 2 * inset) - sh * scale) / 2
    xy = [(ox + (x - min(xs)) * scale, oy + (y - min(ys)) * scale) for x, y in zip(xs, ys)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    stops = "".join(
        f'<circle cx="{xy[s["point"]][0]:.1f}" cy="{xy[s["point"]][1]:.1f}" r="7" fill="#fff" stroke="#059669" stroke-width="4"><title>{esc(s["name"][LANG])}</title></circle>'
        for s in j["stages"][:-1])
    ex, ey = xy[-1]
    title = esc(j["title"][LANG])
    return (f'<svg class="journey-map" viewBox="0 0 {w} {h}" role="img" aria-label="{T(f"Map of the {title} journey", f"Carte du voyage {title}")}" '
            f'style="width:100%;height:auto;border-radius:20px;background:#E8EFE6;display:block;margin:28px 0;">'
            f'<polyline points="{line}" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline points="{line}" fill="none" stroke="#059669" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'{stops}<circle cx="{ex:.1f}" cy="{ey:.1f}" r="13" fill="#EA580C" stroke="#fff" stroke-width="4"/></svg>')

def build_journey(jid):
    j = JOURNEYS[jid]
    key = ("journey", jid)
    a = A("walkquest")
    title, region = j["title"][LANG], j["region"][LANG]
    cum = journey_km(j)
    km = cum[-1]
    steps = round(km / STRIDE_KM, -2)
    days = max(1, math.ceil(km / (10_000 * STRIDE_KM)))
    km_txt = f"{number(km, 1)} km"
    steps_txt = number(steps)
    q = T(f"How many steps is {title}?", f"Combien de pas pour {title} ?")
    ans = T(f"About {steps_txt} steps ({km_txt}), with an average step of 76 cm. At 10,000 steps a day, that's about {days} day{'s' if days > 1 else ''} of walking.",
            f"Environ {steps_txt} pas ({km_txt}), avec un pas moyen de 76 cm. À 10 000 pas par jour, cela représente environ {days} jour{'s' if days > 1 else ''} de marche.")
    access = (T("Included in WalkQuest Premium.", "Inclus dans WalkQuest Premium.") if j["premium"]
              else T("Free in WalkQuest.", "Gratuit dans WalkQuest."))
    stops = "".join(
        f'<li><strong>{esc(s["name"][LANG])}</strong> <span style="color:var(--ink-faint)">· {number(cum[s["point"]], 1)} km</span></li>'
        for s in j["stages"])
    page_title = T(f"{title}: a walking journey with WalkQuest", f"{title} : un voyage à pied avec WalkQuest")
    desc = T(f"Walk {title} ({region}) from home: {km_txt}, {len(j['stages'])} stops, about {steps_txt} steps. WalkQuest turns your everyday steps into real journeys on iPhone.",
             f"Faites le voyage {title} ({region}) depuis chez vous : {km_txt}, {len(j['stages'])} étapes, environ {steps_txt} pas. WalkQuest transforme vos pas du quotidien en vrais voyages sur iPhone.")
    extra_head = ""
    if released("walkquest"):
        extra_head = f'<meta name="apple-itunes-app" content="app-id={APPS["walkquest"]["appstore_id"]}, app-argument={page_url(key)}">\n'
    jsonld = [webpage_jsonld(key, page_title, f"{page_url(('app', 'walkquest'))}#app"),
              crumbs_jsonld([("SuiteForge", page_url("home")), ("WalkQuest", page_url(("app", "walkquest"))), (title, page_url(key))]),
              faq_jsonld([(q, ans)])]
    favicon = f'<link rel="icon" type="image/webp" href="{ver("/walkquest/icon.webp")}">' if has("/walkquest/icon.webp") else None
    return f'''{head(page_title, desc, key, body_style=theme(a), jsonld=jsonld, extra_head=extra_head, og=og_image("walkquest"), favicon=favicon)}
{site_header(key, "walkquest")}
<main class="legal" id="main">
  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d'Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><a href="{page_path(("app", "walkquest"))}">WalkQuest</a><span>/</span><span>{esc(title)}</span></nav>
  <p class="eyebrow">{T("WalkQuest journey", "Voyage WalkQuest")}</p>
  <h1>{esc(title)}</h1>
  <p class="lede">{esc(region)} · {km_txt} · {len(j["stages"])} {T("stops", "étapes")}</p>
  {journey_svg(j)}
  <h2>{esc(q)}</h2>
  <p>{esc(ans)}</p>
  <h2>{T("Stops", "Étapes")}</h2>
  <ol>{stops}</ol>
  <h2>{T("Walk it from home", "Faites-le depuis chez vous")}</h2>
  <p>{T("WalkQuest turns the steps your iPhone already counts into real journeys: every step moves you along the map, stop after stop. No account, no ads, and your steps never leave your iPhone.",
        "WalkQuest transforme les pas que votre iPhone compte déjà en vrais voyages : chaque pas vous fait avancer sur la carte, étape après étape. Pas de compte, pas de publicité, et vos pas ne quittent jamais votre iPhone.")} {access}</p>
  <p style="margin-top:24px;">{appstore_badge("walkquest")}</p>
  <p style="margin-top:40px;"><a href="{page_path(("app", "walkquest"))}">← {T("Back to", "Retour à")} WalkQuest</a></p>
</main>
{site_footer("walkquest")}
{scripts()}'''

# ---------------------------------------------------------------------------
# ROUTINEFLOW SHARED ROUTINE — target of the app's "Share routine" link
# (https://suiteforge.app/[fr/]routineflow/r/#<data>, opened in the app as a universal link).
# The routine is in the fragment, never sent to the server: assets/routine-share.js
# decodes it in the browser. Not indexed (no content without a link).
# ---------------------------------------------------------------------------
ROUTINEFLOW_APP_ID = "5CADUTAX9N.com.suiteforge.routineflow"

def build_shared_routine():
    key = ("shared_routine",)
    a = A("routineflow")
    store = routineflow_store_link("shared_routine")
    title = T("A routine shared with you — RoutineFlow", "Une routine partagée avec vous — RoutineFlow")
    desc = T("Someone shared a RoutineFlow routine with you. Add it to the app in one tap.",
             "On vous a partagé une routine RoutineFlow. Ajoutez-la à l'app en un geste.")
    extra_head = f'<meta name="apple-itunes-app" content="app-id={APPS["routineflow"]["appstore_id"]}">\n'
    favicon = f'<link rel="icon" type="image/webp" href="{ver("/routineflow/icon.webp")}">' if has("/routineflow/icon.webp") else None
    badge = (f'<a class="appstore" href="{store}" aria-label="{T("Download RoutineFlow on the App Store", "Télécharger RoutineFlow dans l\'App Store")}">'
             f'{APPLE}<span><small>{T("Download on the", "Télécharger dans l\'")}</small><strong>App Store</strong></span></a>')
    return f'''{head(title, desc, key, body_style=theme(a), extra_head=extra_head, og=og_image("routineflow"), favicon=favicon, robots="noindex, follow")}
{site_header(key, "routineflow")}
<main class="legal" id="main" data-steps="{T("{n} steps", "{n} étapes")}" data-own-pace="{T("at your own pace", "à votre rythme")}">
  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d'Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><a href="{page_path(("app", "routineflow"))}">RoutineFlow</a><span>/</span><span>{T("Shared routine", "Routine partagée")}</span></nav>
  <p class="eyebrow">{T("Shared routine", "Routine partagée")}</p>
  <h1 id="r-name">{T("A RoutineFlow routine", "Une routine RoutineFlow")}</h1>
  <p class="lede" id="r-meta"></p>
  <ol id="r-steps" hidden></ol>
  <p id="r-error" hidden>{T("This link is incomplete: ask for it again, or copy it in full.", "Ce lien est incomplet : redemandez-le ou copiez-le en entier.")}</p>
  <p style="margin-top:24px;"><a class="btn btn-primary" id="r-open" href="{page_path(("app", "routineflow"))}">{T("Open in RoutineFlow", "Ouvrir dans RoutineFlow")}</a></p>
  <h2>{T("Don't have RoutineFlow yet?", "Pas encore RoutineFlow ?")}</h2>
  <p>{T("Install the app, then come back to this link and tap “Open in RoutineFlow”: the routine is added in one tap. RoutineFlow guides each step out loud and can keep distracting apps locked until you're done.",
        "Installez l'app, puis revenez sur ce lien et touchez « Ouvrir dans RoutineFlow » : la routine s'ajoute en un geste. RoutineFlow guide chaque étape à voix haute et peut bloquer les apps qui distraient tant que la routine n'est pas faite.")}</p>
  <p style="margin-top:24px;">{badge}</p>
  <p style="margin-top:32px;color:var(--ink-faint);">{T("The routine is contained in the link itself: it isn't sent to any server, not even ours.", "La routine est contenue dans le lien lui-même : elle n'est envoyée à aucun serveur, pas même le nôtre.")}</p>
</main>
{site_footer("routineflow")}
<script src="{ver("/assets/routine-share.js")}" defer></script>
{scripts()}'''

# ---------------------------------------------------------------------------
# ROUTINEFLOW TEMPLATES — one page per ready-made routine, plus an index, so the
# routines can be found on the web (2.1 spec §2.5).
# Data: routineflow/templates.json, copied from the Xcode project by sync_routineflow_templates.py.
# The app's pitches say "tu"; the site says "vous", hence its own short introductions.
# ---------------------------------------------------------------------------
with open(os.path.join(ROOT, "routineflow", "templates.json"), encoding="utf-8") as _f:
    ROUTINE_TEMPLATES = json.load(_f)
TEMPLATES_BY_ID = {t["id"]: t for t in ROUTINE_TEMPLATES}

TEMPLATE_INTRO = {
    "morning_energy": ("A glass of water, some stretching, two minutes of deep breathing and a cool shower: a gentle way to wake your body up before breakfast.",
                       "Un verre d'eau, quelques étirements, deux minutes de respiration profonde et une douche fraîche : de quoi réveiller le corps en douceur avant le petit-déjeuner."),
    "morning_calm": ("For a start without rushing: some daylight, ten minutes of meditation, a few lines in a journal, then tea or coffee, slowly.",
                     "Pour démarrer sans précipitation : un peu de lumière, dix minutes de méditation, quelques lignes de journal, puis un thé ou un café sans se presser."),
    "morning_express": ("When time is short: a glass of water, three stretches and two minutes to plan the day.",
                        "Quand le temps manque : un verre d'eau, trois étirements et deux minutes pour planifier la journée."),
    "evening_calm": ("Prepare tomorrow, turn the screens off, read for ten minutes and breathe: a simple transition into the night.",
                     "Préparer le lendemain, éteindre les écrans, lire dix minutes et respirer : une transition simple vers la nuit."),
    "evening_no_screen": ("Half an hour without screens before bed: a quick tidy-up, a warm shower, some reading, then three good things from the day.",
                          "Une demi-heure sans écran avant de dormir : un petit rangement, une douche chaude, de la lecture, puis trois bonnes choses de la journée."),
    "skincare_evening": ("Remove makeup, cleanse, then serum and moisturizer: each step with its own timer, so none gets rushed.",
                         "Démaquillage, nettoyage, sérum et crème hydratante : chaque étape a son minuteur, pour ne rien bâcler."),
    "desk_break": ("Stand up, look far away, loosen your neck and shoulders, drink some water: a short break between two screen sessions.",
                   "Se lever, regarder au loin, détendre la nuque et les épaules, boire un verre d'eau : une courte pause entre deux sessions d'écran."),
    "before_work": ("Clear the desk, set one goal for the session and turn on a Focus mode before you start.",
                    "Ranger le bureau, fixer un objectif pour la session et activer un mode Concentration avant de commencer."),
    "mobility_10": ("Six gentle movements, from neck to ankles, to loosen up in ten minutes.",
                    "Six mouvements doux, de la nuque aux chevilles, pour se dérouiller en dix minutes."),
    "breathing_478": ("Settle in, then breathe in for 4 seconds, hold for 7 and breathe out for 8, a few minutes in a row.",
                      "Vous vous installez, puis vous inspirez 4 secondes, retenez 7 et expirez 8, pendant quelques minutes."),
    "reset_2min": ("A minute of slow breathing, a glass of water, a minute of stretching: a breather when the day gets heavy.",
                   "Une minute de respiration lente, un verre d'eau, une minute d'étirement : de quoi souffler quand la journée devient lourde."),
    "slow_weekend": ("Coffee in peace, a walk outside, a call to someone you love and some reading: a weekend morning that takes its time.",
                     "Un café au calme, une balade dehors, un appel à un proche et un moment de lecture : une matinée de week-end qui prend son temps."),
}
assert set(TEMPLATE_INTRO) == set(TEMPLATES_BY_ID), "a template is missing its site introduction"

TEMPLATE_KIND = {
    "morning": ("morning routine", "routine du matin"),
    "evening": ("evening routine", "routine du soir"),
    "focus": ("focus routine", "routine de concentration"),
    "body": ("body and breathing routine", "routine corps et respiration"),
    "quick": ("quick routine", "routine express"),
}

def duration_text(seconds):
    """5 min, 30 s, 1 min 30 s, 1 h 5 min."""
    h, rest = divmod(int(seconds), 3600)
    m, s = divmod(rest, 60)
    if h:
        return f"{h} h" + (f" {m} min" if m else "")
    if m:
        return f"{m} min" + (f" {s} s" if s else "")
    return f"{s} s"

def template_seconds(t):
    return sum(st["seconds"] for st in t["steps"] if st["timed"])

def template_app_link(t):
    """routineflow://r#… — the shared-routine format of the app (RoutineShareLink.swift)."""
    payload = {"v": 1, "n": t["name"][LANG], "i": t["icon"], "c": t["color"],
               "s": [{"n": st["name"][LANG], "i": st["icon"], "d": st["seconds"], "t": st["timed"]} for st in t["steps"]]}
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return "routineflow://r#" + base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

APPSTORE_PROVIDER_TOKEN = "128717008"  # App Store Connect campaign links (pt)

def routineflow_store_link(campaign):
    """Campaign link counted in App Store Connect › Acquisition › Campaigns."""
    country = "fr/" if LANG == "fr" else ""
    return (f"https://apps.apple.com/{country}app/apple-store/id{APPS['routineflow']['appstore_id']}"
            f"?pt={APPSTORE_PROVIDER_TOKEN}&ct={campaign}&mt=8")

def routineflow_badge(campaign):
    return (f'<a class="appstore" href="{routineflow_store_link(campaign)}" aria-label="{T("Download RoutineFlow on the App Store", "Télécharger RoutineFlow dans l\'App Store")}">'
            f'{APPLE}<span><small>{T("Download on the", "Télécharger dans l\'")}</small><strong>App Store</strong></span></a>')

def build_template(tid):
    t = TEMPLATES_BY_ID[tid]
    key = ("template", tid)
    a = A("routineflow")
    name = t["name"][LANG]
    kind = T(*TEMPLATE_KIND[t["category"]])
    total = template_seconds(t)
    count = len(t["steps"])
    total_txt = duration_text(total)
    page_title = T(f"{name}: a {total // 60}-minute {kind} in {count} steps — RoutineFlow",
                   f"{name} : une {kind} de {total // 60} minutes en {count} étapes — RoutineFlow")
    intro = T(*TEMPLATE_INTRO[tid])
    desc = f"{intro} {T(f'{count} steps, {total_txt}, guided out loud in RoutineFlow.', f'{count} étapes, {total_txt}, guidées à voix haute dans RoutineFlow.')}"
    q = T(f"How long does the {name} routine take?", f"Combien de temps dure la routine {name} ?")
    untimed = sum(1 for st in t["steps"] if not st["timed"])
    ans = T(f"About {total_txt} for the timed steps" + (f", plus {untimed} step{'s' if untimed > 1 else ''} at your own pace." if untimed else "."),
            f"Environ {total_txt} pour les étapes minutées" + (f", plus {untimed} étape{'s' if untimed > 1 else ''} à votre rythme." if untimed else "."))
    steps = "".join(
        f'<li><strong>{esc(st["name"][LANG])}</strong> <span style="color:var(--ink-faint)">· {duration_text(st["seconds"]) if st["timed"] else T("at your own pace", "à votre rythme")}</span></li>'
        for st in t["steps"])
    if t["premium"]:
        access = T("This routine is included in RoutineFlow Premium: find it in the app under “Explore templates”, ready to use or adjust.",
                   "Cette routine est incluse dans RoutineFlow Premium : retrouvez-la dans l'app, dans « Explorer les modèles », prête à l'emploi ou à ajuster.")
        add = ""
    else:
        access = T("This routine is free in RoutineFlow: add it in one tap if the app is installed, and adjust the steps to your taste.",
                   "Cette routine est gratuite dans RoutineFlow : ajoutez-la en un geste si l'app est installée, et ajustez les étapes à votre goût.")
        add = f'<p style="margin-top:24px;"><a class="btn btn-primary" href="{esc(template_app_link(t))}">{T("Add it to RoutineFlow", "L\'ajouter à RoutineFlow")}</a></p>'
    jsonld = [webpage_jsonld(key, page_title, f"{page_url(('app', 'routineflow'))}#app"),
              crumbs_jsonld([("SuiteForge", page_url("home")), ("RoutineFlow", page_url(("app", "routineflow"))),
                             (T("Routines", "Routines"), page_url(("templates",))), (name, page_url(key))]),
              faq_jsonld([(q, ans)])]
    favicon = f'<link rel="icon" type="image/webp" href="{ver("/routineflow/icon.webp")}">' if has("/routineflow/icon.webp") else None
    return f'''{head(page_title, desc, key, body_style=theme(a), jsonld=jsonld, og=og_image("routineflow"), favicon=favicon)}
{site_header(key, "routineflow")}
<main class="legal" id="main">
  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d'Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><a href="{page_path(("app", "routineflow"))}">RoutineFlow</a><span>/</span><a href="{page_path(("templates",))}">{T("Routines", "Routines")}</a><span>/</span><span>{esc(name)}</span></nav>
  <p class="eyebrow">{esc(t["category_name"][LANG])} · {esc(kind)}</p>
  <h1>{esc(name)}</h1>
  <p class="lede">{count} {T("steps", "étapes")} · {total_txt}</p>
  <p>{esc(intro)}</p>
  <h2>{T("The steps", "Les étapes")}</h2>
  <ol>{steps}</ol>
  <h2>{esc(q)}</h2>
  <p>{esc(ans)}</p>
  <h2>{T("Do it with RoutineFlow", "La faire avec RoutineFlow")}</h2>
  <p>{T("RoutineFlow announces each step out loud, runs the timer and moves on by itself, even with the screen locked. It can also keep distracting apps locked until the routine is done.",
        "RoutineFlow annonce chaque étape à voix haute, lance le minuteur et passe à la suivante tout seul, même écran verrouillé. Il peut aussi bloquer les apps qui distraient tant que la routine n'est pas faite.")} {access}</p>
  {add}
  <p style="margin-top:24px;">{routineflow_badge("web_template")}</p>
  <p style="margin-top:40px;"><a href="{page_path(("templates",))}">← {T("All routines", "Toutes les routines")}</a></p>
</main>
{site_footer("routineflow")}
{scripts()}'''

def build_templates_index():
    key = ("templates",)
    a = A("routineflow")
    page_title = T("Ready-made routines: morning, evening, focus — RoutineFlow",
                   "Routines prêtes à l'emploi : matin, soir, concentration — RoutineFlow")
    desc = T(f"{len(ROUTINE_TEMPLATES)} ready-made routines with their steps and durations: morning, evening, focus, body and quick breaks. Free or included in RoutineFlow Premium.",
             f"{len(ROUTINE_TEMPLATES)} routines prêtes à l'emploi, avec leurs étapes et leurs durées : matin, soir, concentration, corps et pauses express. Gratuites ou incluses dans RoutineFlow Premium.")
    groups = ""
    for category in TEMPLATE_KIND:
        items = [t for t in ROUTINE_TEMPLATES if t["category"] == category]
        if not items:
            continue
        rows = "".join(
            f'<li><a href="{page_path(("template", t["id"]))}">{esc(t["name"][LANG])}</a> '
            f'<span style="color:var(--ink-faint)">· {len(t["steps"])} {T("steps", "étapes")} · {duration_text(template_seconds(t))} · '
            f'{T("Premium", "Premium") if t["premium"] else T("free", "gratuite")}</span></li>'
            for t in items)
        groups += f'<h2>{esc(items[0]["category_name"][LANG])}</h2><ul>{rows}</ul>'
    jsonld = [webpage_jsonld(key, page_title, f"{page_url(('app', 'routineflow'))}#app"),
              crumbs_jsonld([("SuiteForge", page_url("home")), ("RoutineFlow", page_url(("app", "routineflow"))),
                             (T("Routines", "Routines"), page_url(key))])]
    favicon = f'<link rel="icon" type="image/webp" href="{ver("/routineflow/icon.webp")}">' if has("/routineflow/icon.webp") else None
    return f'''{head(page_title, desc, key, body_style=theme(a), jsonld=jsonld, og=og_image("routineflow"), favicon=favicon)}
{site_header(key, "routineflow")}
<main class="legal" id="main">
  <nav class="crumbs" aria-label="{T("Breadcrumb", "Fil d'Ariane")}"><a href="{page_path("home")}">SuiteForge</a><span>/</span><a href="{page_path(("app", "routineflow"))}">RoutineFlow</a><span>/</span><span>{T("Routines", "Routines")}</span></nav>
  <p class="eyebrow">RoutineFlow</p>
  <h1>{T("Ready-made routines", "Routines prêtes à l'emploi")}</h1>
  <p class="lede">{T("Each one with its steps and durations, to follow as is or adjust. RoutineFlow guides them step by step, out loud.",
                     "Chacune avec ses étapes et ses durées, à suivre telle quelle ou à ajuster. RoutineFlow les guide pas à pas, à voix haute.")}</p>
  {groups}
  <p style="margin-top:32px;">{routineflow_badge("web_template")}</p>
</main>
{site_footer("routineflow")}
{scripts()}'''

def apple_app_site_association():
    """Lets iOS open journey and shared-routine links in the apps (universal links)."""
    return json.dumps({"applinks": {"details": [
        {"appIDs": [APPLE_TEAM_APP_ID], "components": [
            {"/": "/walkquest/v/*", "comment": "WalkQuest journey"},
            {"/": "/fr/walkquest/v/*", "comment": "WalkQuest journey (French)"}]},
        {"appIDs": [ROUTINEFLOW_APP_ID], "components": [
            {"/": "/routineflow/r/*", "comment": "RoutineFlow shared routine"},
            {"/": "/fr/routineflow/r/*", "comment": "RoutineFlow shared routine (French)"}]}]}}, indent=1) + "\n"

# ---------------------------------------------------------------------------
# WRITE FILES
# ---------------------------------------------------------------------------
def load_dates():
    try:
        with open(DATES_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}

DATES = load_dates()

def french_typography(text):
    """Narrow no-break space before ? ! ; : and inside « », so they never start a line."""
    for x in "?!;:":
        text = text.replace(f" {x}", f"\u202f{x}")
    return text.replace("« ", "«\u202f").replace(" »", "\u202f»")

def write(path, content):
    """Write a generated file. Pages carry MODIFIED: it becomes the date their content last
    changed (content hash kept in .page-dates.json), so dateModified and sitemap lastmod stay honest."""
    if MODIFIED in content or path.endswith("index.html"):
        digest = hashlib.md5(content.encode("utf-8")).hexdigest()
        known = DATES.get(path)
        if not known or known["hash"] != digest:
            DATES[path] = {"hash": digest, "date": TODAY}
        content = content.replace(MODIFIED, DATES[path]["date"])
    if path.startswith("fr/"):
        content = french_typography(content)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("  ✓", path)

def build_llms_txt():
    """/llms.txt: a plain-text summary of the site for AI assistants (llmstxt.org convention). English."""
    out = ["# SuiteForge", "",
           "> SuiteForge is an independent studio from France making privacy-first iPhone apps for health, habits, "
           "relationships and learning. No accounts, no ads, no tracking: data stays on the user's device.", "",
           f"Contact: {CONTACT}", f"French version of the site: {DOMAIN}/fr/", "",
           "## About", "",
           f"SuiteForge is one person: {PUBLISHER}, who lives near Paris, is Franco-Serbian and spent 25 years in banking "
           "before making iPhone apps, without a developer background. He makes apps to create, have fun and learn while "
           "being useful, and builds the apps he needs for himself and his family:", ""]
    out += [f"- {APPS[s]['name']}, in his words: \"{WHY[s][0]}\"" for s in ORDER if s in WHY]
    out += ["", f"More: [Why SuiteForge]({page_url(('about',), 'en')})" + (f" · [LinkedIn]({FOUNDER_LINKEDIN})" if FOUNDER_LINKEDIN else ""), ""]
    if GUIDES:
        out += ["## Guides", ""]
        out += [f"- [{g['en']['title']}]({page_url(('guide', g['id']), 'en')}) (French: {page_url(('guide', g['id']), 'fr')}): {g['en']['desc']}" for g in GUIDES]
        out += [""]
    out += ["## Apps", ""]
    for slug in ORDER:
        a = APPS[slug]
        status = f"App Store: {appstore_url(slug)}" if released(slug) else "Coming soon to the App Store"
        out.append(f"- [{a['name']}]({DOMAIN}/{slug}/): {a['category_label']}. {a['seo_desc']} {a.get('price_note', '')}. {status}.")
    for slug in ORDER:
        a = APPS[slug]
        out += ["", f"## {a['name']}", "", a["hero_sub"], ""]
        out += [f"- {t}: {d}" for t, d, _ in a["features"]]
        c = a.get("compare")
        if c and c.get("summary"):
            out += ["", f"Comparison with {', '.join(c['rivals'])} (US App Store listings, checked {c['checked']}): {c['summary']}"]
        out += ["", "Questions:", ""] + [f"- {q} {ans}" for q, ans in a["faq"]]
        out += ["", f"- [Privacy Policy]({DOMAIN}/{slug}/privacy/)", f"- [Terms of Use]({DOMAIN}/{slug}/terms/)",
                f"- [French page]({DOMAIN}/fr/{slug}/)"]
    out += ["", "## About SuiteForge", ""] + [f"- {q} {ans}" for q, ans in HOME_FAQ_EN]
    return "\n".join(out) + "\n"

# AI crawlers named explicitly: they are welcome (answers in ChatGPT, Claude, Perplexity, Gemini).
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot"]

def all_pages():
    """Every indexable page: (key, sitemap priority)."""
    pages = [("home", "1.0"), (("about",), "0.7"), (("notice",), "0.2")]
    pages += [(("guides",), "0.7")] + [(("guide", g["id"]), "0.7") for g in GUIDES]
    for slug in ORDER:
        pages += [(("app", slug), "0.8"), (("legal", slug, "privacy"), "0.3"), (("legal", slug, "terms"), "0.3")]
    for slug in LEGAL_ONLY:
        pages += [(("legal", slug, "privacy"), "0.3"), (("legal", slug, "terms"), "0.3")]
    pages += [(("journey", jid), "0.5") for jid in JOURNEYS]
    pages += [(("templates",), "0.6")] + [(("template", t["id"]), "0.5") for t in ROUTINE_TEMPLATES]
    return pages

def build_page(key):
    if key == "home":
        return build_home()
    if key[0] == "notice":
        return build_notice()
    if key[0] == "about":
        return build_about()
    if key[0] == "guide":
        return build_guide(key[1])
    if key[0] == "guides":
        return build_guides_index()
    if key[0] == "app":
        return build_landing(key[1])
    if key[0] == "journey":
        return build_journey(key[1])
    if key[0] == "templates":
        return build_templates_index()
    if key[0] == "template":
        return build_template(key[1])
    return build_privacy(key[1]) if key[2] == "privacy" else build_terms(key[1])

if __name__ == "__main__":
    print("Generating SuiteForge site...")
    for lang in LANGS:
        LANG = lang
        for key, _ in all_pages():
            write(file_of(key, lang), build_page(key))
        # Not in the sitemap: no content without a shared link.
        write(file_of(("shared_routine",), lang), build_shared_routine())
    if GERMAN_LIVE:
        LANG = "de"
        for key in GERMAN_PAGES:
            write(file_of(key, LANG), build_page(key))
    LANG = "en"
    write("404.html", build_404())

    # Sitemap with both languages, each URL announcing its translation (hreflang).
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
    for key, pr in all_pages():
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{page_url(key, l)}"/>' for l in langs_of(key))
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{page_url(key, "en")}"/>'
        for lang in langs_of(key):
            sitemap += (f"  <url><loc>{page_url(key, lang)}</loc><lastmod>{DATES[file_of(key, lang)]['date']}</lastmod>"
                        f"<changefreq>monthly</changefreq><priority>{pr}</priority>{alts}</url>\n")
    sitemap += "</urlset>\n"
    write("sitemap.xml", sitemap)
    robots = "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_BOTS)
    write("robots.txt", robots + f"Sitemap: {DOMAIN}/sitemap.xml\n")
    write("llms.txt", build_llms_txt())
    write("CNAME", "suiteforge.app\n")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    # GitHub Pages skips dot-folders unless Jekyll is turned off; .well-known must be served.
    write(".nojekyll", "")
    write(".well-known/apple-app-site-association", apple_app_site_association())
    with open(DATES_FILE, "w", encoding="utf-8") as f:
        json.dump(DATES, f, indent=1, sort_keys=True)
    print("Done.")
