---
layout: assignment
permalink: /Projects/Final
title: "CS274: Computer Architecture - Final Project"


info:
  purpose: "This project pulls the course together: digital logic, datapaths, memory and control. You design a circuit or hardware simulation of your own, then teach it to the class as a tutorial they could reproduce. You also practice real systems teamwork: proposing a design, dividing the work and coordinating through version control."
  tilt:
    task: "In a team of two or three, get a project approved, design a circuit with a breadboard, a microcontroller or VHDL, write it up as a tutorial, and present it live with a speaking role for everyone."
    criteria: "I look for an approved proposal, a design that works in general and not just on one example, a tutorial a classmate could reproduce, everyone's contributions in version control, and a presentation in which every student speaks. The rubric below lists every item."
  coursenum: CS274
  points: 100
  goals:
    - To demonstrate the fundamental concepts of computer architecture in a unified project
    - To work effectively as a member of a small group using collaborative tools for software development
  first_draft:
    description: "A short first draft, scored 1 to 3 in each category. Submit it by its due date and use the feedback in your final draft."
    rubric:
      - description: "Problem and scope"
        one: "The problem or the goal is unclear."
        two: "The problem is stated, but the scope is too big or too vague to finish."
        three: "A clear problem and a scope you can finish in the time left."
      - description: "Plan and milestones"
        one: "No plan for the remaining work."
        two: "A plan, but the steps or dates are missing."
        three: "Steps with dates and who does what, ready to check against."
      - description: "Evidence of progress"
        one: "No work to show yet."
        two: "Some work to show, but little of it supports the plan."
        three: "Work you can show that supports the plan, with what you learned so far."
      - description: "Submitted on time"
        one: "Submitted two or more days late, or not at all."
        two: "Submitted up to one day late."
        three: "Submitted on or before the due date and time."
      - description: "Documentation"
        one: "No notes on the work."
        two: "Notes or a short readme that is incomplete."
        three: "A short readme or notes naming the team, roles, and what exists so far."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or hard to tell apart by name."
        two: "The files are present, but the names or the layout are unclear."
        three: "The needed files are present, named as the assignment says (or by a clear convention you use consistently), and in a clean folder with no extras."
  rubric:
    - weight: 6
      description: "Approved proposal and group document"
      preemerging: "No proposal was submitted or approved"
      beginning: "The proposal was sent late or was not approved before work began"
      progressing: "The proposal was approved but one detail (a member's responsibilities or the summary) was thin"
      proficient: "A proposal naming every member (2 or 3), summarizing the project, and listing each member's responsibilities was sent by each member and approved by the instructor before work began"
    - weight: 13
      description: "Design performs the approved task"
      preemerging: "It does not perform the task, or cannot be demonstrated"
      beginning: "It performs only part of the task, or only a narrow fixed case"
      progressing: "It performs the task but fails one intended case because of a small fault (a miswired signal, a control input, or a timing issue)"
      proficient: "The circuit, microcontroller program, or VHDL simulation performs the task in the approved proposal in its stated cases"
    - weight: 8
      description: "Correct for general cases, not one example"
      preemerging: "No generality is shown"
      beginning: "It works for one fixed case only"
      progressing: "It works for the main case and one other"
      proficient: "The system works for the general cases the proposal describes, tested with several inputs or scenarios"
    - weight: 6
      description: "Demonstration"
      preemerging: "There is no demonstration"
      beginning: "The demonstration is partial or shows only the final result"
      progressing: "The demonstration works but one part cannot be checked"
      proficient: "The system is shown working (live, recorded, or in simulation), with outputs the audience can check"
    - weight: 6
      description: "Components described"
      preemerging: "Components are not described"
      beginning: "Only some are described, or without roles"
      progressing: "Most components are described"
      proficient: "The tutorial names each component (units, VHDL entities, or program modules) and the role of each"
    - weight: 6
      description: "Flow of information described"
      preemerging: "The flow is not described"
      beginning: "The flow is described for only part of the system"
      progressing: "The flow is described but pin or signal details are missing"
      proficient: "The tutorial describes the signals, buses, register transfers, or messages between components, including pin or signal assignments or entity interfaces"
    - weight: 4
      description: "Diagram or schematic"
      preemerging: "No diagram is included"
      beginning: "The diagram is incomplete or does not match the build"
      progressing: "The diagram is correct but unlabeled in places"
      proficient: "A clear, labeled diagram or schematic shows the design and matches the build"
    - weight: 6
      description: "Tutorial a classmate could reproduce"
      preemerging: "No tutorial steps are given"
      beginning: "The steps are described at a high level only"
      progressing: "The steps are mostly complete but one is missing"
      proficient: "The steps (parts list, wiring or code, build, run, and expected result) are in order and precise enough to rebuild the system"
    - weight: 4
      description: "Every member's contribution in version control"
      preemerging: "No version control or initials are used"
      beginning: "Only one or two members show contributions"
      progressing: "One member's contribution is thin or unclear"
      proficient: "The version control history (or initialed or pseudonymed code sections) shows meaningful check-ins by every member"
    - weight: 4
      description: "Presentation with a role for every student. If you present virtually, your overall project grade cannot exceed a B. If you do not present, it cannot exceed a C."
      preemerging: "No presentation, or most students do not speak"
      beginning: "The presentation covers only part of the project, or one student does not speak"
      progressing: "The presentation is complete but one student has a minimal role"
      proficient: "The team presents live, every student has a speaking role, and the talk covers the design, demo, and what was learned"
    - weight: 5
      description: "Submitted on time"
      preemerging: "Not submitted before it closes, 10 days after the due date."
      beginning: "Submitted two or more days late, before it closes. The 10% per day late penalty also applies."
      progressing: "Submitted up to one day late. The 10% late penalty also applies."
      proficient: "Submitted on or before the due date and time."
    - weight: 3
      description: "Submission logistics"
      preemerging: "You did not submit where the assignment says (for example, you emailed it or shared a link nobody can open), or the submission cannot be opened"
      beginning: "You submitted in the right place, but several details are off, or the grader had to ask you to fix a file or a link"
      progressing: "You submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a duplicate submission, or a missing team member name"
      proficient: "Submitted as one team submission in Canvas (or as the page directs) with a link to the repository or an archive, and every team member named; every link and attachment opens without asking for permission; all team members are listed"
    - weight: 6
      description: "Documented"
      preemerging: "There is no readme, report, or comments, or they do not relate to the work you submitted"
      beginning: "Documentation is thin: the tutorial, comments, and readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the tutorial, comments, and readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The tutorial writeup explains the design, the build, and the run steps, the code or VHDL is commented, and a readme names the team and the roles; a reader can reproduce your work from the documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required files are missing, so you submitted only part of the work"
      beginning: "Two required files are missing, empty, or will not open"
      progressing: "One required file is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the proposal document, the design files (schematic, VHDL, or microcontroller code), the tutorial writeup with its diagram, and the presentation slides"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "You included several stray items, or an old or duplicate copy makes it unclear which version to grade"
      progressing: "You included one or two stray items (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled output, simulator work libraries, IDE or OS files, large videos or data not needed, old copies of the design, or credentials, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Well organized"
      preemerging: "Nothing is organized: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The repository or archive has clear folders (design, docs, slides), the tutorial runs in build order, and the slides follow the same story"
    - weight: 3
      description: "Properly named"
      preemerging: "Names ignore the assignment and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore the assignment, the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
    - weight: 10
      description: "Revision from the first draft"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
tags:
  - project
  
---

## What to Do

The topic is up to you, if I approve it. Multidisciplinary projects with a broader impact are welcome. You may talk to someone outside the department for ideas and context. That person gives context only and does not write any code.

1. **Form a team** of two or three. Write one text document with the names of everyone in the group, a summary of the project, and what each student is responsible for. **Each student** emails this identical document to me. I reply to the **entire** group to approve the project and name the members. If I add or remove anyone, I tell the whole group. That reply is everyone's agreement to their responsibilities. Do this within 3 days of the hand-out date. If you do not, I will assign you to a group and email you.
2. **Pick a design.** Use a breadboard, a microcontroller such as an Arduino, or the VHDL simulation language to design a circuit for one task. Examples:
   - a breadboard CPU
   - an Arduino-based memory or register unit for a small CPU
   - an adder circuit on a breadboard
   - a CPU simulated in VHDL
3. **Use version control.** Use git or another system. **Each student checks in meaningful contributions.** If you do not use version control, comment each code section with the initials or agreed pseudonym of its author.
4. **Build it,** and test it on general cases, not on one example.
5. **Write it up as a tutorial** that a classmate could reproduce: the components, how information flows between them, and a diagram or schematic.
6. **Present it live.** Prepare the presentation as a team. **Every student has a speaking role.**

For the first draft, turn in your problem and scope, a plan with dates and who does what, and the work you can show so far.

### If a Teammate Is Not Contributing

Start by emailing the student, copying me, with the specific tasks from the proposal that they agreed to and a deadline to reply. If they do not respond within 2 days, tell me by email. I will look into it, and I may move one or more members to other groups or remove the student from the group. I will email everyone involved.

## What to Turn In

Make one team submission in Canvas with a link to your repository (or a zip). One team member submits, and the submission lists every member. Each student also emails the proposal document for approval, as in step 1. Include:

- the proposal document
- your design files (schematic, VHDL or microcontroller code), in folders such as `design`, `docs` and `slides`
- your tutorial with its diagram
- a readme naming the team and the roles
- your presentation slides

Put the project name and team on the repository, documents and slides, and name files clearly with one convention. Leave out compiled output, simulator work libraries, IDE or operating system files, large videos or data you do not need, old copies and credentials. If you submit a repository, add a `.gitignore`. The first draft goes in the same way, with whatever you have by its due date.

## How It Is Graded

The rubric at the bottom of this page has one row for each requirement above, plus rows for turning the work in on time, documenting it, including every file, leaving out extras, organizing it and naming it well. If your work matches every Proficient entry, you have full credit. The first draft is scored 1 to 3 in each of its rows, and the final rubric asks how you used that feedback.

## Self-Check

- Everyone has a commit, or initials on their code sections.
- Your design works on at least two inputs you did not use while building it.
- A classmate could follow your tutorial without asking you anything. Ask one to try.
- Each student has a part in the presentation.
- The Canvas submission lists every member.
