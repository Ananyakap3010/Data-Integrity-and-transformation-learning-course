Excelra AI Learning Repository – Data Integrity & Digital Transformation
Project Blueprint (Master Design Document v1.0)
1. Project Vision

Create a premium, portfolio-quality interactive e-learning experience that feels closer to Duolingo + Notion + Detective Game than a PowerPoint course.

Instead of reading slides, learners solve a pharmaceutical mystery while learning Data Integrity and Digital Transformation.

2. Learning Goals

By the end of the module learners should be able to:

Explain what Data Integrity means
Understand ALCOA+ Principles
Understand Digital Transformation in Pharma
Identify data integrity violations
Recognize common regulatory expectations
Apply concepts using real pharmaceutical scenarios
Solve a final investigation
3. Target Audience

Fresh Graduates

Knowledge Level:

Beginner
No Life Sciences background
First day in industry

Needs:

Visual learning
Small content chunks
Interactive examples
Real-life analogies
Gamification
4. Course Duration

30–45 minutes

Structure:

Introduction (3 min)
Story Setup (2 min)
Learning Chapters (25–30 min)
Interactive Activities (8 min)
Final Detective Assessment (5 min)
5. Theme
Detective Notebook

Learner becomes

Junior Data Integrity Investigator

Mission:

A pharmaceutical company is preparing for an inspection.

Several digital records have been altered.

Your job:

Find the source before the regulator arrives.

6. Story Characters
Dr. Maya

Senior Scientist

Guide

Alex

New Graduate

Represents learner

Inspector Morgan

Regulatory Inspector

Challenges learner

Shadow User

Unknown person manipulating records.

Identity revealed in final assessment.

7. Visual Identity

Main Theme

Modern Laboratory

Notebook

Pink aesthetic

Soft gradients

Glassmorphism

Minimal icons

Rounded cards

Color Palette

Primary

Pink #FF4FA3

Secondary

Purple #7C4DFF

Background

#FFF7FB

Dark

#2D2D2D

Success

#22C55E

Warning

#FFB703

Danger

#EF4444

Fonts

Headings

Poppins

Body

Inter

Numbers

JetBrains Mono

8. UI Style

Homepage

Hero banner

Animated particles

Notebook cover

Start Investigation button

Cards

Rounded

Shadow

Hover animations

Gradient borders

Navigation

Timeline

Progress tracker

Sticky sidebar

Breadcrumb

Animations

Fade

Slide

Notebook page flip

Typewriter

Progress fill

Badge unlock

Confetti

9. Learning Strategy

Every lesson follows one structure

Problem

↓

Story

↓

Concept

↓

Visual

↓

Real Pharma Example

↓

Mini Activity

↓

Key Takeaway

↓

Knowledge Check

10. Chapter Structure
Chapter 1

The Missing Laboratory Record

Introduction to Data Integrity

Chapter 2

ALCOA+

Chapter 3

Common Data Integrity Issues

Chapter 4

Digital Transformation

Chapter 5

Cloud

AI

Automation

Audit Trails

Electronic Records

Chapter 6

Regulatory Expectations

FDA

MHRA

WHO

GxP

Chapter 7

Real Pharmaceutical Case Study

Chapter 8

Final Investigation

11. Gamification

Experience Points

Badges

Notebook clues

Evidence cards

Case file

Progress meter

Achievements

Hidden clues

Final score

Certificate

12. Interactive Components

Clickable evidence board

Flip cards

Timeline

Drag & Drop

Scenario decisions

Matching game

Image hotspots

Animated flowchart

Fill missing audit trail

True/False challenge

Mini escape room

13. Assessment Style

Instead of MCQs

Learner solves

"The Case of the Modified Batch Record"

Evidence

Emails

Audit trails

Screenshots

Lab notebook

System logs

Need to identify:

What happened?
Which ALCOA principle broke?
Risk level
Correct action
14. UI Pages

Landing Page

↓

Mission Briefing

↓

Notebook Dashboard

↓

Chapter Pages

↓

Activity Pages

↓

Case File

↓

Evidence Room

↓

Final Investigation

↓

Score Dashboard

↓

Certificate

15. Streamlit Architecture
app.py

components/
    hero.py
    cards.py
    navbar.py
    timeline.py
    badges.py
    quiz.py
    animations.py

pages/
    intro.py
    chapter1.py
    chapter2.py
    ...
    final_case.py

assets/
    css/
    js/
    images/
    icons/
    audio/

data/
    questions.json
    story.json
    clues.json

utils/
    progress.py
    scoring.py
16. HTML/CSS Design

Custom HTML

Glassmorphism

Floating cards

CSS animations

Progress bars

Custom buttons

Hover effects

Animated SVG

Responsive layout

Minimal Streamlit widgets

17. Audio

Notebook flip

Button click

Evidence unlock

Correct answer

Wrong answer

Mission complete

(Optional mute toggle)

18. Deliverables

✔ Interactive Streamlit Application

✔ Premium HTML/CSS Components

✔ Story-Based Learning

✔ Responsive Design

✔ Gamification

✔ Assessment Engine

✔ Progress Tracking

✔ Certificate Generator

✔ Portfolio-Quality UI

19. Project Standards (Our Rules)

Every future screen must satisfy these principles:

Every lesson begins with a story hook.
No page should contain large text blocks; content is split into digestible cards.
Every concept includes at least one visual or interaction.
Consistent pink pharmaceutical aesthetic across all screens.
Detective notebook theme remains throughout the experience.
Smooth animations and polished transitions.
Every chapter ends with a quick knowledge check.
Learners earn points, badges, and clues that carry into the final investigation.
The final assessment integrates concepts from all previous chapters instead of using isolated multiple-choice questions.
