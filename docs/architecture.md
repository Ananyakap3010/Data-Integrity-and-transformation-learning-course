Excelra AI Learning Repository
Software Architecture & Folder Structure (Production-Ready)

The project should follow a modular architecture where content, UI, game logic, and data remain independent. This makes it easy to add future courses (e.g., GxP, Pharmacovigilance, Clinical Trials) without rewriting the application.

High-Level Architecture
                           User
                             │
                             ▼
                  Streamlit Application
                             │
     ┌───────────────────────┼────────────────────────┐
     │                       │                        │
     ▼                       ▼                        ▼
Navigation Engine      Story Engine            Progress Engine
     │                       │                        │
     └──────────────┬────────┴───────────────┬────────┘
                    ▼                        ▼
            Learning Content          Gamification Engine
                    │                        │
                    ▼                        ▼
            Interactive Activities    XP • Badges • Clues
                    │                        │
                    └──────────────┬─────────┘
                                   ▼
                           Assessment Engine
                                   │
                                   ▼
                         Certificate Generator
Project Folder Structure
excelra-data-integrity-learning/

│
├── app.py
├── requirements.txt
├── README.md
├── config.py
├── .streamlit/
│   └── config.toml
│
├── assets/
│   ├── css/
│   │   ├── style.css
│   │   ├── animations.css
│   │   ├── cards.css
│   │   ├── buttons.css
│   │   ├── timeline.css
│   │   ├── detective.css
│   │   └── certificate.css
│   │
│   ├── js/
│   │   ├── particles.js
│   │   ├── confetti.js
│   │   ├── typing.js
│   │   └── animations.js
│   │
│   ├── images/
│   │   ├── hero/
│   │   ├── chapters/
│   │   ├── backgrounds/
│   │   ├── evidence/
│   │   ├── characters/
│   │   ├── icons/
│   │   └── certificates/
│   │
│   ├── audio/
│   │   ├── click.mp3
│   │   ├── unlock.mp3
│   │   ├── success.mp3
│   │   ├── pageflip.mp3
│   │   └── background.mp3
│   │
│   └── fonts/
│
├── pages/
│   ├── 00_Home.py
│   ├── 01_Mission_Briefing.py
│   ├── 02_Chapter1_DataIntegrity.py
│   ├── 03_Chapter2_ALCOA.py
│   ├── 04_Chapter3_DI_Issues.py
│   ├── 05_Chapter4_DigitalTransformation.py
│   ├── 06_Chapter5_AI_Cloud.py
│   ├── 07_Chapter6_Regulations.py
│   ├── 08_CaseStudy.py
│   ├── 09_FinalInvestigation.py
│   ├── 10_Scoreboard.py
│   └── 11_Certificate.py
│
├── components/
│   ├── navbar.py
│   ├── hero.py
│   ├── sidebar.py
│   ├── footer.py
│   ├── cards.py
│   ├── detective_notebook.py
│   ├── badges.py
│   ├── clues.py
│   ├── progressbar.py
│   ├── timeline.py
│   ├── dialogs.py
│   ├── character.py
│   ├── animations.py
│   ├── quiz.py
│   ├── dragdrop.py
│   ├── matching.py
│   ├── hotspot.py
│   ├── flipcards.py
│   ├── evidence_board.py
│   ├── score_popup.py
│   └── certificate_template.py
│
├── story/
│   ├── characters.json
│   ├── dialogues.json
│   ├── chapters.json
│   ├── clues.json
│   ├── evidence.json
│   └── ending.json
│
├── content/
│   ├── chapter1.md
│   ├── chapter2.md
│   ├── chapter3.md
│   ├── chapter4.md
│   ├── chapter5.md
│   ├── chapter6.md
│   ├── glossary.md
│   └── references.md
│
├── data/
│   ├── quiz_questions.json
│   ├── detective_cases.json
│   ├── assessment.json
│   ├── glossary.json
│   ├── achievements.json
│   ├── badges.json
│   └── progress.json
│
├── utils/
│   ├── loader.py
│   ├── session.py
│   ├── scoring.py
│   ├── progress.py
│   ├── badge_system.py
│   ├── clue_manager.py
│   ├── certificate.py
│   ├── animations.py
│   ├── validators.py
│   └── helpers.py
│
├── styles/
│   ├── colors.py
│   ├── typography.py
│   ├── spacing.py
│   └── themes.py
│
├── certificates/
│   ├── template.png
│   └── generated/
│
├── tests/
│   ├── test_quiz.py
│   ├── test_progress.py
│   ├── test_story.py
│   └── test_scoring.py
│
└── docs/
    ├── wireframes/
    ├── ui_guidelines.pdf
    ├── architecture.pdf
    └── screenshots/
Core Modules
Module	Purpose
Home	Landing page with hero banner and Start Investigation
Mission Briefing	Introduces story, characters, and objectives
Learning Chapters	Interactive lessons with activities
Story Engine	Drives the detective narrative
Evidence Board	Displays collected clues
Gamification	XP, badges, achievements, and progress
Assessment Engine	Final mystery investigation
Certificate	Generates a completion certificate
Session State

The application will use Streamlit session state to persist learner progress during a session:

session_state

learner_name
current_chapter
xp
level
badges
completed_lessons
quiz_scores
collected_clues
evidence_found
final_score
certificate_ready
theme
music
Navigation Flow
Home
  │
  ▼
Mission Briefing
  │
  ▼
Chapter 1
  │
  ▼
Activity
  │
  ▼
Knowledge Check
  │
  ▼
Unlock Next Chapter
  │
  ▼
Chapter 2
  │
  ▼
...
  │
  ▼
Case Study
  │
  ▼
Evidence Board
  │
  ▼
Final Investigation
  │
  ▼
Score Dashboard
  │
  ▼
Certificate
Design System
Colors: Pink (#FF4FA3), Purple (#7C4DFF), Soft White (#FFF7FB), Dark Gray (#2D2D2D), Success Green (#22C55E), Warning Amber (#FFB703), Error Red (#EF4444)
Typography: Poppins (headings), Inter (body), JetBrains Mono (code/data)
Visual Style: Glassmorphism, rounded cards, soft shadows, notebook textures, laboratory illustrations, subtle pharmaceutical motifs
Animations: Fade, slide, page flip, hover effects, badge unlocks, progress fills, confetti on completion
Scalability

This architecture is designed to support multiple learning repositories in the future. By changing only the content/, story/, and data/ folders, the same framework can be reused for additional Excelra courses such as Pharmacovigilance, Clinical Trials, GxP, Regulatory Affairs, Medical Writing, or Bioinformatics while preserving the same UI, gamification, and assessment engine.