# Excelra AI Learning Repository

# Software Design Document (SDD)

## Volume 1 – Foundation & Core Experience

**Project Name:** Excelra AI Learning Repository – Data Integrity & Digital Transformation

**Platform:** Streamlit + Python + HTML + CSS + JavaScript (minimal)

**Version:** 1.0

**Theme:** Detective Notebook × Digital Pharma × Interactive Learning

---

# 1. Executive Summary

## Vision

Create a premium, story-driven learning application that transforms traditional compliance training into an engaging detective investigation.

Rather than reading slides, learners investigate a pharmaceutical data integrity incident while mastering foundational concepts through interactive experiences, quizzes, and gamified challenges.

---

# 2. Product Objectives

### Primary Goal

Teach Data Integrity & Digital Transformation in a memorable, beginner-friendly manner.

### Secondary Goals

* Increase learner engagement
* Encourage active learning
* Reinforce knowledge through storytelling
* Showcase modern UI/UX
* Build a reusable learning platform for future Excelra courses

---

# 3. User Personas

## Persona 1 – Fresh Graduate

Age: 20–25

Knowledge:

* Beginner
* No pharmaceutical experience

Needs:

* Simple explanations
* Visual learning
* Interactive practice

---

## Persona 2 – New Employee

Needs:

* Quick onboarding
* Regulatory awareness
* Practical scenarios

---

# 4. User Journey

```text
Login
   │
Dashboard
   │
Mission Briefing
   │
Learning Module
   │
Interactive Activity
   │
Knowledge Check
   │
XP + Badge + Clue
   │
Next Module
   │
Evidence Locker
   │
Final Investigation
   │
Scoreboard
   │
Certificate
```

---

# 5. Global Layout

```
┌───────────────────────────────────────────────────────┐
│                     TOP NAVIGATION                    │
├───────────────┬───────────────────────────────────────┤
│               │                                       │
│               │                                       │
│               │                                       │
│   SIDEBAR     │          MAIN CONTENT                 │
│               │                                       │
│               │                                       │
│               │                                       │
├───────────────┴───────────────────────────────────────┤
│                  FOOTER + PROGRESS                    │
└───────────────────────────────────────────────────────┘
```

---

# 6. Login Screen

## Objective

Welcome learners into the investigation rather than presenting a standard login form.

---

## Background

* Soft pink laboratory
* Detective notebook on desk
* Sticky notes
* Glass coffee mug
* Excel sheets
* Tablet showing audit trail
* Subtle floating particles

---

## Left Panel

Illustration

Title:

**Welcome Investigator**

Subtitle:

"Every record tells a story. Can you uncover the truth?"

Animated notebook opening.

---

## Right Panel

Glassmorphism login card.

Fields:

* Full Name
* Employee ID (optional)
* Email
* Organization
* Start Learning button

---

## Validation

Required:

* Name
* Email

Invalid email → animated warning.

Empty fields → shake animation.

Success → notebook closes and transitions to dashboard.

---

## Welcome Animation

Sequence:

1. Notebook opens.
2. Excelra logo appears.
3. Detective badge fades in.
4. Welcome message types onto screen.
5. CTA glows.
6. Fade transition to Dashboard.

---

# 7. Dashboard

Purpose:

Provide a mission control center.

---

## Hero Banner

Mission Status

"Inspection begins in 3 Days"

Progress ring

Current level

XP

---

## Widget 1

Continue Learning

Displays:

Current chapter

Resume button

Estimated remaining time

---

## Widget 2

Investigation Progress

Timeline

Completed clues

Remaining clues

---

## Widget 3

XP Tracker

Level

Current XP

XP to next level

---

## Widget 4

Recent Badges

Last three unlocked badges

Animated hover effect

---

## Widget 5

Today's Mission

Displays next objective

Example:

"Investigate the Missing Laboratory Record"

---

## Widget 6

Quick Statistics

* Lessons completed
* Quiz accuracy
* Practice activities
* Clues collected

---

# 8. Sidebar

Always visible.

Collapsible.

Notebook aesthetic.

---

## Sections

🏠 Dashboard

📖 Mission Briefing

🧬 Learning Modules

🧪 Practice Lab

🕵 Investigation

📂 Evidence Locker

🃏 Knowledge Cards

🏆 Achievements

👤 Profile

⚙ Settings

---

Active item:

Pink gradient

Rounded pill

Soft shadow

---

Collapsed mode:

Icons only.

Tooltip on hover.

---

# 9. Top Navigation

Contains:

Excelra Logo

Course Name

Search

XP

Notifications

Dark Mode

Music Toggle

Profile

---

# 10. Learning Module Template

Every module uses the same structure.

---

## Module Header

Title

Illustration

Mission Number

Estimated time

XP reward

Difficulty

---

## Learning Objective

Three concise outcomes.

---

## Story Hook

A short dialogue advances the investigation.

---

## Theory Section

Presented as glass cards.

One concept per card.

Each card includes:

* Title
* Explanation
* Visual
* Pharma example

---

## Interactive Example

Example formats:

* Timeline reconstruction
* Clickable hotspot
* Audit trail explorer

---

## Practical Activity

Learner performs a task related to the concept.

Immediate feedback is provided.

---

## Quiz

3–5 questions.

Mix of:

* Multiple choice
* True/False
* Match
* Sequence

---

## Rewards

Completion grants:

* XP
* One clue
* Progress update
* Badge (when applicable)

---

## Unlock Condition

Score ≥70%.

If not achieved, learner can retry after reviewing key concepts.

---

# 11. Dashboard UX Rules

* Maximum of six widgets visible at once.
* Each card uses glassmorphism with rounded corners.
* Animations are under 500 ms.
* Progress updates instantly after completing activities.
* XP changes animate smoothly.
* Detective narrative is reflected in mission titles and alerts.

---

# 12. Global Design Tokens

Spacing: 8 px grid

Card radius: 20 px

Button radius: 14 px

Primary gradient:
Pink → Purple

Shadows:
Soft, low elevation

Animations:
Fade, slide, scale, page flip

---

# 13. Accessibility

* Keyboard navigation
* Screen-reader-friendly labels
* High-contrast text
* Adjustable font size
* Optional reduced-motion mode
* Responsive layout for desktop and tablet

---

# 14. Technical Mapping

## Python Modules

* app.py
* auth.py
* dashboard.py
* navigation.py
* progress.py
* scoring.py
* session_manager.py

## HTML Components

* Hero banner
* Glass cards
* Progress ring
* XP widget
* Mission card
* Badge card
* Timeline

## CSS Modules

* variables.css
* layout.css
* cards.css
* buttons.css
* forms.css
* sidebar.css
* dashboard.css
* animations.css

## Required Assets

### Images

* Excelra logo
* Pink laboratory background
* Detective notebook
* Scientist character
* Investigator badge
* Dashboard hero illustration
* Sticky notes
* Evidence board preview
* Laboratory equipment icons

### Lottie Animations

* Notebook opening
* Floating particles
* Badge unlock
* XP increase
* Loading microscope
* Mission complete
* Confetti

### Icon Set

* Home
* Book
* Microscope
* Flask
* Shield
* Clipboard
* Search
* User
* Trophy
* Folder
* Puzzle piece
* Gear
* Bell
* Moon
* Sun
* Download
* Certificate
* Star
* Check circle
* Lock

---

# 15. Success Criteria

A learner should be able to:

* Log in and begin a mission in under one minute.
* Clearly understand current progress from the dashboard.
* Navigate to any learning section in one click.
* Complete a module through a consistent learning flow.
* Feel immersed in a detective investigation from login to completion.
* Finish the experience with a certificate, collected evidence, badges, and measurable learning progress.
