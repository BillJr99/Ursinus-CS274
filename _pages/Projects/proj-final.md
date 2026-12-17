---
layout: assignment
permalink: /Projects/Final
title: "CS274: Computer Architecture - Final Project"


info:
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
      - description: "Submitted on time and documented"
        one: "Late, or no notes on the work."
        two: "On time, with notes or a short readme that is incomplete."
        three: "On time, with a short readme or notes naming the team, roles, and what exists so far."
      - description: "Files, organization, and naming"
        one: "Files are missing, disorganized, or unnamed."
        two: "The files are present, but names (against the assignment, or a consistent convention of your choosing) or layout are unclear."
        three: "The needed files are present, named as the assignment specifies (or with a clear, consistent convention of your choosing), and in a clean folder with no extras."
  rubric:
    - weight: 6
      description: "Approved proposal and group document"
      preemerging: "No proposal was submitted or approved"
      beginning: "The proposal was sent late or was not approved before work began"
      progressing: "The proposal was approved but one detail (a member's responsibilities or the summary) was thin"
      proficient: "A proposal naming every member (2 or 3), summarizing the project, and listing each member's responsibilities was sent by each member and approved by the instructor before work began"
    - weight: 14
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
      description: "Presentation with a role for every student"
      preemerging: "No presentation, or most students do not speak"
      beginning: "The presentation covers only part of the project, or one student does not speak"
      progressing: "The presentation is complete but one student has a minimal role"
      proficient: "The team presents live, every student has a speaking role, and the talk covers the design, demo, and what was learned"
    - weight: 4
      description: "Submitted on time"
      preemerging: "Submitted 6 to 10 days late, or not submitted at all (the deliverable closes 10 days after its due date, and nothing is accepted in finals week)"
      beginning: "Submitted 3 to 5 days late (a 30% to 50% late penalty)"
      progressing: "Submitted 1 or 2 days late (a 10% to 20% late penalty at 10% per day)"
      proficient: "Submitted on or before the due date and time, with no late penalty"
    - weight: 3
      description: "Submission logistics"
      preemerging: "Not submitted where the assignment says (for example, emailed or shared through a link nobody can open), or the submission cannot be opened"
      beginning: "Submitted in the right place, but several details are off, or the grader had to ask for a file or a link to be fixed"
      progressing: "Submitted in the right place, but one detail is off: a wrong file type, a link that needs access, a second duplicate submission, or a missing team member name"
      proficient: "Submitted as one team submission in Canvas (or as the page directs) with a link to the repository or an archive, and every team member named, using the repository or archive and documents the page names; every link and attachment opens without asking for permission; all team members are listed"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the tutorial, comments, and readme mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the tutorial, comments, and readme), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The tutorial writeup explains the design, the build, and the run steps, the code or VHDL is commented, and a readme names the team and the roles; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the proposal document, the design files (schematic, VHDL, or microcontroller code), the tutorial writeup with its diagram, and the presentation slides"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no compiled output, simulator work libraries, IDE or OS files, large videos or data not needed, old copies of the design, or credentials, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The repository or archive has clear folders (design, docs, slides), the tutorial runs in build order, and the slides follow the same story"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"
    - weight: 10
      description: "Use of first-draft feedback"
      preemerging: "No sign that the first-draft feedback was read, and the revision does not mention it."
      beginning: "The feedback is mentioned, but the revision changes little."
      progressing: "The revision changes things in response to the feedback, and a short note says what changed and why."
      proficient: "The revision responds to the feedback throughout, and a short reflection says what changed, what did not, and why."
tags:
  - project
  
---

### Purpose

This project is your opportunity to unify the concepts of the course -- digital logic, datapaths, memory, and control -- in a hardware or hardware-simulation artifact of your own design.  Along the way you will practice the collaborative skills of real systems work: proposing a design, dividing responsibilities, coordinating through version control, and presenting your work as a reproducible tutorial.

### Task

In this project, you will propose a topic of your choosing and a group of at least 2 and up to 3 total members.  The project must be approved by the instructor before it may commence, but the topic is entirely up to you.  Multidisciplinary projects with a broader impact are encouraged, and you are welcome to collaborate with a stakeholder outside the department for inspiration on potential projects (this person is not to contribute code, only disciplinary context).

You may use git or another version control system to coordinate between your team.  **Each student shall contribute by checking in meaningful contributions to the project on the version control system.  If a version control system is not used, code sections should be commented with the initials or recognized pseudonym of the student.**

Using a breadboard, microcontroller (for example, Arduino), or the VHDL hardware simulation language, you will design a circuit to accomplish a particular task, and then write up and present your project to the class in the form of a tutorial that they could reproduce.

Example projects include:

* A breadboard CPU
* An Arduino-based memory or register unit to support a small CPU
* An adder circuit on a breadboard 
* A CPU simulated in the VHDL language

Finally, prepare as a team a project presentation that you will present live to the class for final presentations.  **Each student must have a speaking role** at the presentation.

## Group Formation

To form a group, students should draft a text document including the names of all students in the group, a summary of the proposed project, and a breakdown of each student's responsibilities on the team.  **Each student** should send this identical document to me for approval via e-mail.  I will respond via e-mail to the **entire** group notifying them that the project has been approved, and which members are on the team.  If I add or remove members from the team, I will notify the entire group via e-mail.  This shall constitute agreement of the project responsibilities by all members of the team.

Students who do not submit the proposal document described above (even if they are named in another group's proposal) within 3 days of the project hand-out date will be assigned to a group and notified via e-mail.

Should a member of the team fail to participate to the standards set in the proposal document described above, one or more members of the group shall notify that student via e-mail of specific tasks from the proposal document that have been agreed to, along with a deadline to communicate with the group (copy me on the e-mail message).  If the student does not respond within 2 days of that message, the group should notify me via e-mail, and I will investigate and, if appropriate, I may re-organize the team by moving one or more members to other groups (whom I will notify via e-mail), or by removing the student from the group (whom I will notify via e-mail).  

## What to Turn In

- **Files:** your proposal document (the group names, a summary of the project, and each member's responsibilities), your design files (schematic, VHDL, or microcontroller code), your tutorial writeup with its diagram, a readme that names the team and the roles, and your presentation slides. Each student must also have a speaking role in the live presentation.
- **Where and format:** Make one team submission in Canvas with a link to your repository (or a zip archive). One team member submits, and the submission lists every team member. Per the Group Formation section, each student also e-mails the proposal document to the instructor for approval. Use clear folders such as `design`, `docs`, and `slides`.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names; put the project name and team on the repository, documents, and slides.
- **Leave out:** compiled output, simulator work libraries, IDE or OS files, large videos or data you do not need, old copies of the design, and credentials. If you submit a repository, add a `.gitignore` so these files are never committed, and no secrets, passwords, or personal data.
- The first draft is turned in the same way, with whatever you have working by its due date.
