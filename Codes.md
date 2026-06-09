Here's the complete UI/UX layout spec for all pages of Vocan Career, including the sidebar and the updated flow.

---

## 🏗 Overall Shell Layout

```
┌─────────────────────────────────────────────────────────┐
│                      SIDEBAR (240px)    │   MAIN AREA   │
│  ┌─────────────────────────────────┐   │               │
│  │  Logo                           │   │               │
│  │─────────────────────────────────│   │               │
│  │  Nav Links                      │   │  Page content │
│  │                                 │   │  renders here │
│  │  Bottom: User Profile + Logout  │   │               │
│  └─────────────────────────────────┘   │               │
└─────────────────────────────────────────────────────────┘
```

The sidebar is **persistent on desktop**, collapses to a **slide-in drawer on mobile** triggered by a hamburger icon.

---

## 🗂 Sidebar Layout

```
┌────────────────────────┐
│  🔷 Vocan  Career      │  ← Logo + product name (top, 64px)
├────────────────────────┤
│                        │
│  ◉  Discover           │  ← active state: left accent bar + bg fill
│  ○  My Career          │  ← disabled if no career selected yet
│  ○  Roadmap            │  ← disabled if no career selected yet
│  ○  Quiz History       │
│                        │
├────────────────────────┤
│  ── Progress ──        │  ← section label
│  Python        ████░░  │  ← mini step progress bars
│  ML            ██░░░░  │
│  DSA           ░░░░░░  │
├────────────────────────┤
│  [Avatar]  Aditya  ⋯   │  ← bottom: avatar + name + kebab menu
└────────────────────────┘
```

**Sidebar states per nav item:**

| Item | Condition |
| --- | --- |
| Discover | Always active |
| My Career | Unlocked after career is selected |
| Roadmap | Unlocked after career is selected |
| Quiz History | Always visible, shows empty state if none |

---

## 📄 Page 1 — `/discover` (Chat + Assessment)

This is the entry point. It's a **full-height AI chat workspace**.

```
┌──────────────────────────────────────────────────────┐
│ SIDEBAR │                                            │
│         │   ┌──────────────────────────────────┐   │
│         │   │  Stage Pills (top of chat area)   │   │
│         │   │  [Chat] › [Assessment] › [Match]  │   │
│         │   └──────────────────────────────────┘   │
│         │                                            │
│         │   ┌──────────────────────────────────┐   │
│         │   │                                  │   │
│         │   │   Welcome Block (first load):    │   │
│         │   │   ┌──────────────────────────┐  │   │
│         │   │   │  "Discover your path"    │  │   │
│         │   │   │  serif heading           │  │   │
│         │   │   │  subtitle text           │  │   │
│         │   │   │  [Chip] [Chip] [Chip]    │  │   │
│         │   │   └──────────────────────────┘  │   │
│         │   │                                  │   │
│         │   │   AI Message bubble              │   │
│         │   │   User Message bubble            │   │
│         │   │                                  │   │
│         │   │   ┌──[QUIZ CARD INLINE]───────┐  │   │
│         │   │   │  Progress bar ────────░   │  │   │
│         │   │   │  Question text (serif)    │  │   │
│         │   │   │  ┌──────┐  ┌──────┐      │  │   │
│         │   │   │  │ Opt A│  │ Opt B│      │  │   │
│         │   │   │  └──────┘  └──────┘      │  │   │
│         │   │   │  ┌──────┐  ┌──────┐      │  │   │
│         │   │   │  │ Opt C│  │ Opt D│      │  │   │
│         │   │   │  └──────┘  └──────┘      │  │   │
│         │   │   │           [Continue →]    │  │   │
│         │   │   └───────────────────────────┘  │   │
│         │   └──────────────────────────────────┘   │
│         │                                            │
│         │   ┌──────────────────────────────────┐   │
│         │   │ ✏ Ask about your career goals... │   │  ← floating input
│         │   │                            [↑]   │   │
│         │   └──────────────────────────────────┘   │
└──────────────────────────────────────────────────────┘
```

**Key UX details:**

- Assessment quiz **slides in as a chat message** — not a page redirect
- Option cards are large (`min-height: 68px`), grid 2×2
- Only one question visible at a time — previous question fades out, next slides up (Framer Motion)
- Input is **disabled** while quiz is in progress (show tooltip: *"Complete the assessment first"*)
- Stage pills update in real time as user progresses

---

## 📄 Page 2 — `/career` (Career Cards)

After the assessment, the user is routed here (or it renders inline in chat and then expands to full page).

```
┌──────────────────────────────────────────────────────┐
│ SIDEBAR │                                            │
│         │   AI Engineer is your top match 🎯         │  ← heading
│         │   "Based on your responses, here are..."   │  ← sub
│         │                                            │
│         │   ┌────────── CAREER CARD ─────────────┐  │
│         │   │  🤖                                 │  │
│         │   │  AI Engineer                        │  │
│         │   │  ████ Very High Scope  ₹6L–₹25L+   │  │
│         │   │  ─────────────────────────────────  │  │
│         │   │  Suitability   Skill     Interview  │  │
│         │   │  88%  ████░    72% ██░   58% █░░    │  │
│         │   │  ─────────────────────────────────  │  │
│         │   │  Why this fits you:                 │  │
│         │   │  · Strong logical thinking          │  │
│         │   │  · Loves building products          │  │
│         │   │  ─────────────────────────────────  │  │
│         │   │  Skills to build:                   │  │
│         │   │  [Python] [ML] [Deep Learning]      │  │
│         │   │  ─────────────────────────────────  │  │
│         │   │  [  ✦ Select this Career Path  ]    │  │  ← CTA
│         │   └────────────────────────────────────┘  │
│         │                                            │
│         │   ── Other Matches ──                      │
│         │   [Data Scientist 85%]  [PM 80%]           │  ← smaller cards
└──────────────────────────────────────────────────────┘
```

**Key UX details:**

- **Top card** = best match, full width, fully expanded
- **Other matches** = compact horizontal cards below, 2-per-row grid
- Selecting a career triggers a **confirmation modal** (subtle, not jarring):
    
    > *"Set AI Engineer as your career path? You can change this later."* → [Confirm] [Cancel]
    > 
- Score bars animate in on mount (staggered, 0.8s ease-out)
- After confirmation → redirect to `/roadmap`

---

## 📄 Page 3 — `/roadmap` (Skill Roadmap)

```
┌──────────────────────────────────────────────────────┐
│ SIDEBAR │                                            │
│  (shows │   Your Roadmap · AI Engineer               │  ← heading
│  mini   │   3 of 5 skills completed   ████░░  60%   │  ← overall progress
│  progr- │   ─────────────────────────────────────── │
│  ess    │                                            │
│  bars   │   ┌──── Step 1: Python Fundamentals ────┐ │
│  here)  │   │  ✅ COMPLETED                        │ │  ← green node
│         │   │  Variables, loops, functions, OOP    │ │
│         │   │  [View notes]                        │ │
│         │   └─────────────────────────────────────┘ │
│         │        │                                   │
│         │   ┌──── Step 2: DSA ────────────────────┐ │
│         │   │  ⬡ CURRENT STEP                     │ │  ← purple/active
│         │   │  Arrays, trees, Big O, graphs        │ │
│         │   │  [Mark as Complete]                  │ │  ← CTA button
│         │   └─────────────────────────────────────┘ │
│         │        │                                   │
│         │   ┌──── Step 3: Machine Learning ───────┐ │
│         │   │  🔒 LOCKED                           │ │  ← gray, locked
│         │   │  Complete DSA first                  │ │
│         │   └─────────────────────────────────────┘ │
│         │        │  (remaining steps...)             │
└──────────────────────────────────────────────────────┘
```

**Key UX details:**

- Connecting **vertical line** between nodes (1px, dashed for locked, solid for done/active)
- Clicking **"Mark as Complete"** does NOT immediately call the API — it opens the **Quiz Panel** (below)
- Locked steps have a **hover tooltip**: *"Complete DSA to unlock this"*
- Overall progress bar at the top updates live

### Quiz Panel (inline, below the active step)

When "Mark as Complete" is clicked, the quiz **expands inline** below the step card with a smooth height animation:

```
┌──── Step 2: DSA ────────────────────────────────────┐
│  ⬡ CURRENT STEP                                     │
│  [Mark as Complete] ← clicked                       │
│                                                     │
│  ┌─── Verify your knowledge ────────────────────┐  │
│  │  📋  Question 1 of 1                          │  │
│  │                                               │  │
│  │  "What is the average time complexity         │  │
│  │   of binary search?"                          │  │
│  │                                               │  │
│  │  ┌──────────────┐  ┌──────────────┐          │  │
│  │  │   O(n)       │  │   O(log n) ✓ │ ← sel    │  │
│  │  └──────────────┘  └──────────────┘          │  │
│  │  ┌──────────────┐  ┌──────────────┐          │  │
│  │  │   O(n log n) │  │   O(1)       │          │  │
│  │  └──────────────┘  └──────────────┘          │  │
│  │                                               │  │
│  │                        [Submit Answer]        │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

---

## 📄 Page 4 — Quiz Result States (inline on `/roadmap`)

### ✅ Pass State

```
┌─── Result ──────────────────────────────────────────┐
│                                                     │
│   ✅  Correct!                                      │
│   "DSA verified. You have a solid grasp of          │
│    binary search and tree traversal."               │
│                                                     │
│   Step unlocked: Machine Learning →                 │
│                                                     │
│   Ready to test yourself in a real interview?       │
│   ┌──────────────────────────────────────────┐     │
│   │  🎙 Go to Vocan Interview  →              │     │
│   └──────────────────────────────────────────┘     │
│   [Stay on Roadmap]                                 │
└─────────────────────────────────────────────────────┘
```

### ❌ Fail State

```
┌─── Result ──────────────────────────────────────────┐
│                                                     │
│   ✗  Not quite                                      │
│   "You missed questions on Big O notation and       │
│    tree traversal. These need more practice."       │
│                                                     │
│   Weak areas: [Big O] [Tree Traversal]              │
│                                                     │
│   Want focused help on these topics?                │
│   ┌──────────────────────────────────────────┐     │
│   │  📚 Go to Vocan Study  →                 │     │
│   └──────────────────────────────────────────┘     │
│   [Try the Quiz Again]   [Stay on Roadmap]          │
└─────────────────────────────────────────────────────┘
```

**Key UX details for results:**

- Result panel **replaces** the quiz panel with a smooth cross-fade
- Weak area pills (fail state) are pre-populated from the API response `weak_topics[]`
- "Go to Vocan Interview / Study" links open in a **new tab** (they're separate apps)
- Passing a step triggers a **subtle confetti burst** (canvas-based, 800ms) + the step node animates to green

---

## 📄 Page 5 — `/quiz-history`

```
┌──────────────────────────────────────────────────────┐
│ SIDEBAR │   Quiz History                             │
│         │   ─────────────────────────────────────── │
│         │                                            │
│         │   [All]  [Passed]  [Failed]   ← filter tabs│
│         │                                            │
│         │   ┌──────────────────────────────────────┐│
│         │   │  DSA · Passed · 2 Jun 2026            ││
│         │   │  Score: 1/1  ·  Took 42s              ││
│         │   │  [View Details ›]                     ││
│         │   └──────────────────────────────────────┘│
│         │                                            │
│         │   ┌──────────────────────────────────────┐│
│         │   │  Python · Failed · 1 Jun 2026         ││
│         │   │  Score: 0/1  ·  Weak: Lists, Dicts    ││
│         │   │  [Retry Quiz]  [Go to Study ›]        ││
│         │   └──────────────────────────────────────┘│
│         │                                            │
│         │   (empty state if no history):             │
│         │   📋  No quizzes yet.                      │
│         │   Complete a roadmap step to get started.  │
└──────────────────────────────────────────────────────┘
```

---

## 📄 Auth Pages — `/login` & `/signup`

These are **full-screen, no sidebar** (auth layout wrapper).

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│              🔷  Vocan Career                        │  ← centered logo
│                                                      │
│         ┌────────────────────────────────────┐      │
│         │                                    │      │
│         │   Sign in to your account          │      │
│         │                                    │      │
│         │   Email ──────────────────────     │      │
│         │   Password ────────────────────    │      │
│         │                                    │      │
│         │   [        Sign In        ]        │      │
│         │   ─────────── or ───────────       │      │
│         │   [G  Continue with Google ]       │      │
│         │                                    │      │
│         │   Don't have an account? Sign up   │      │
│         └────────────────────────────────────┘      │
│                                                      │
│         Firebase handles auth · Token → localStorage │  ← fine print
└──────────────────────────────────────────────────────┘
```

---

## 🎨 Design Token Summary

| Token | Value |
| --- | --- |
| Background | `#0a0a0b` |
| Surface | `#111114` |
| Surface elevated | `#18181d` |
| Border | `#ffffff10` / `#ffffff1c` |
| Text primary | `#f0eff4` |
| Text muted | `#9d9ab6` |
| Accent (purple) | `#7c6af7` |
| Success (green) | `#34d399` |
| Warning (amber) | `#f59e0b` |
| Error (red) | `#f87171` |
| Font heading | Instrument Serif (italic) |
| Font body | DM Sans |
| Border radius | 10px / 14px / 18px |

---

## 🔄 Auth Flow (Firebase SDK)

```
User signs up / logs in
        ↓
Firebase SDK → getIdToken()
        ↓
Store in localStorage as "vocan_token"
        ↓
Axios interceptor reads token on every request:
  Authorization: Bearer <token>
        ↓
On 401 → call currentUser.getIdToken(true) → refresh + retry
        ↓
On logout → removeItem("vocan_token") → redirect to /login
```

---

## 📱 Responsive Behavior

| Breakpoint | Sidebar | Layout |
| --- | --- | --- |
| `> 1024px` | Persistent, 240px | Side by side |
| `768–1024px` | Collapsed, icon-only (48px) | Side by side |
| `< 768px` | Hidden, hamburger → drawer | Full width |