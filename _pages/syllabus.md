---
layout: syllabus
tags: [syllabus]
permalink: /
title: "CS274: Computer Architecture"

info:
  course_number: CS274
  course_sections: 
  - section: "A"
  course_title: "Computer Architecture"
  credit_hours: "4 Semester Hours"
  course_homepage: "https://www.billmongan.com/Ursinus-CS274/"
  class_notebook: https://ursinuscollege365-my.sharepoint.com/personal/wmongan_ursinus_edu/Documents/Class%20Notebooks/CS274%20Spring%202025
  teamshelproom: https://teams.microsoft.com/l/channel/19%3AYMywmkt9yNYVBXxiMLa35Nh2hrBWQvCmek66CBdNlJA1%40thread.tacv2/?groupId=43517804-3739-4e1a-8c36-2a4e60bad2a9&tenantId=921f1c03-8689-4e60-a722-f5ea581e00fe
  ical: files/CS274.ics
  course_prerequisites: "CS174"
  course_start_date: "2025/01/20"
  course_end_date: "2025/05/07"
  course_description: "Hierarchical structure of computer architecture, number systems, arithmetic operations, codes, switching algebra, logic gates, assembly language programming. Prerequisite: CS-174. Offered in the spring semester. Three hours of lecture and one hour of laboratory per week. Four semester hours."
  welcome_message: "Welcome to CS274!"
  issspecifictutoring: https://web.archive.org/web/20220517164212/https://ursinus.edu/offices/institute-for-student-success/tutoring-services/computer-science-group-tutoring/
  questions: |
    Specifically, we will collectively consider questions like:
    <ul>
    <li>What happens inside the circuitry of the computer when one executes an instruction of code?</li>
    <li>How are numbers, text, and instructions represented electrically within the computer?</li>
    <li>What is a floating point value and how is it abstracted and represented within the computer using well-known standards?</li>
    <li>How are fixed circuits within the computer controlled dynamically to execute each custom instruction we write?</li>
    <li>If a CPU is so fast, and our memory is comparatively slow, how do we design a memory system that can keep up with the CPU?</li>
    <li>How do we optimize CPU and instruction designs for increased performance?</li>
    </ul>  
  class_meets_days:
    isM: true
    isT: false
    isW: true
    isR: true
    isF: true 
    isS: false
    isU: false
  class_meets_locations:
  - section:
    - day: "M"
      starttime: "9:00 AM"
      endtime: "9:50 AM"
      place: "PFA 107"
    - day: "W"
      starttime: "9:00 AM"
      endtime: "9:50 AM"
      place: "PFA 107"
    - day: "R"
      starttime: "9:00 AM"
      endtime: "9:50 AM"
      place: "PFA 107"      
    - day: "F"
      starttime: "9:00 AM"
      endtime: "9:50 AM"
      place: "PFA 107"
  midtermexam: 
    - mdate: "TBD"
      mstarttime: "TBD"
      mendtime: "TBD"
      mroom: "TBD"      
  finalexam: 
    - fdate: "2025/05/14"
      fstarttime: "1:00 PM"
      fendtime: "4:00 PM"
      froom: "Regular Class Period"
  late_penalty_per_period: 10
  late_penalty_period: "day"
  deliverable_lock_days: 10
  banner: |
    <div style="width: 100%; display: table; border-collapse:separate; border-spacing:5px;">
    <div style="width: 100%; display: table-row;">
        <div style="display: table-cell; padding:5px; width:25%">
            <a title="Own work based on:NE555 astable.png, CC BY-SA 3.0 &lt;http://creativecommons.org/licenses/by-sa/3.0/&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:555_esquema.png"><img width="100%" alt="555 esquema" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/555_esquema.png"></a>
        </div>
        <div style="display: table-cell; padding:5px; width:25%">
            <a title="Inductiveload, Public domain, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:MIPS_Architecture_(Pipelined).svg"><img width="100%" alt="MIPS Architecture (Pipelined)" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/MIPS_Architecture_(Pipelined).svg"></a>
        </div>
        <div style="display: table-cell; padding:5px; width:25%">
            <a title="Thomas Nguyen, CC BY-SA 4.0 &lt;https://creativecommons.org/licenses/by-sa/4.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Intel_C8086.jpg"><img width="100%" alt="Intel C8086" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Intel_C8086.jpg"></a>
        </div>     
        <div style="display: table-cell; padding:5px; width:25%">
            <a title="chris.jervis, CC BY-SA 2.0 &lt;https://creativecommons.org/licenses/by-sa/2.0&gt;, via Wikimedia Commons" href="https://commons.wikimedia.org/wiki/File:Intel_Core_i7-940_bottom.jpg"><img width="100%" alt="Intel Core i7-940 bottom" src="https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/Intel_Core_i7-940_bottom.jpg"></a>
        </div>         
    </div>
    </div>
    
instructors:
- name: William Mongan
  title: Professor
  email: wmongan@ursinus.edu
  phone: "610-409-3410"
  office: "Pfahler Hall 101L"
  webpage_url: "http://www.billmongan.com"
  picture: https://www.billmongan.com/images/profile.png
  officehours:
  - day: "M"
    starttime: "11:00 AM"
    endtime: "12:00 PM"
    location: "Pfahler 101L"        
  - day: "W"
    starttime: "11:00 AM"
    endtime: "12:00 PM"
    location: "Pfahler 101L" 
  - day: "R"
    starttime: "10:00 AM"
    endtime: "12:00 PM"
    location: "Pfahler 101L"     
  - day: "F"
    starttime: "11:00 AM"
    endtime: "12:00 PM"
    location: "Pfahler 101L" 
  
textbooks:
- title: "Computer Organization and Design MIPS Edition: The Hardware/Software Interface"
  authors: "David A. Patterson and John L. Hennessy"
  edition: "6th Edition"
  isbn: "978-0128201091"
  link: false
  isrequired: true 
  freelyavailable: false
- title: "Computer System Architecture"
  authors: "M. Morris Mano"
  edition: "3rd Edition"
  isbn: "978-0131755635"
  link: false
  isrequired: false 
  freelyavailable: false  

objectives:
- objective: "To relate code to control signals that direct processor components and datapath to compute"
- objective: "To design components for a computer processor at an electrical level"
- objective: "To integrate electrical circuits into a unified datapath for a processor"

goals:
- goal: "To optimize code for processor execution"
- goal: "To express computer code as a series of control inputs to electrical circuits"
- goal: "To convert numeric inputs from a decimal number system in terms of hexadecimal or binary number systems"
- goal: "To perform computer arithmetic using electrical circuits"
- goal: "To write code in the MIPS assembly language that use iteration, conditionals, and recursion"
- goal: "To design components for a CPU design"
- goal: "To resolve CPU starvation by exploiting a memory hierarchy"
- goal: "To express floating point values according to the IEEE 754 standard"

grade_breakdown:
- category: "Programming Assignments"
  weight: "15%"
- category: "Labs"
  weight: "25%"
- category: "Written Assignments"
  weight: "10%"
- category: "Participation and Quizzes"
  weight: "5%"
- category: "Midterm Exam"
  weight: "15%"
- category: "Final Project"
  weight: "20%"
- category: "On-Time Submissions"
  weight: "10%"

letter_grades:
- letter: "A+"
  range: "96.9-100"
- letter: "A"
  range: "93-96.89"
- letter: "A-"
  range: "89.5-92.99"
- letter: "B+"
  range: "87-89.49"
- letter: "B"
  range: "83-86.99"
- letter: "B-"
  range: "79.5-82.99"
- letter: "C+"
  range: "77-79.49"
- letter: "C"
  range: "73-76.99"
- letter: "C-"
  range: "69.5-72.99"
- letter: "D+"
  range: "67-69.49"
- letter: "D"
  range: "63-66.99"
- letter: "D-"
  range: "59.5-62.99"
- letter: "F"
  range: "0-59.49"  

schedule:
  - week: "0"
    date: "1"
    title: "Course Overview"
    link: "https://www.billmongan.com/Ursinus-CS274-Overview"
    readings:
      - rtitle: "Why the First Computers Used Light Bulbs"
        rlink: "https://www.youtube.com/watch?v=FU_YFpfDqqA"
      - rtitle: "Working in the Terminal (LiaScript activity)"
        rlink: "https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-Exercises/main/Terminal/liascript-terminal.md"
    deliverables:
      - dtitle: "Programming Assignment: Warmup Handed Out"
        dlink: "./Assignments/Warmup"
        points: 10
        rubricpath: "_pages/Assignments/asmt-warmup.md"
  - week: "0"
    date: "2"
    title: "From Circuits to Systems: the 555 Timer"
    link: "Activities/liascript-circuits.md"
    liapage: true
    deliverables:
      - dtitle: "Participation: Pre-Assessment Handed Out"
        dlink: "./Assignments/Participation/PreAssessment"
        points: 10
        rubricpath: "_pages/Assignments/Participation/participation-preassessment.md"
        submission_types: "written"
    readings:
      - rtitle: "COD Chapter 1"
        rlink: false
      - rtitle: "Eater: Astable 555 Timer"
        rlink: "https://www.youtube.com/watch?v=kRlSFm519Bo"
  - week: "0"
    date: "3"
    title: "Number Systems"
    link: "Activities/liascript-numbersystems.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 2.4, 2.9"
        rlink: false
  - week: "1"
    date: "0"
    title: "Number Systems"
    readings:
      - rtitle: "SCRAM: The New Turing Omnibus"
        rlink: "https://www.cs.jhu.edu/~phi/csf/scram/dewdney-omnibus-scram.pdf" 
    deliverables:
      - dtitle: "Programming Assignment: Warmup Due"
        dlink: "./Assignments/Warmup"
        points: 10
        rubricpath: "_pages/Assignments/asmt-warmup.md"
  - week: "1"
    date: "1"
    title: "Lab: Number Systems"
    deliverables:
      - dtitle: "Lab: Number Systems Handed Out"
        dlink: "./Labs/NumberSystems"
        points: 100
        rubricpath: "_pages/Labs/lab-numbersystems.md"
  - week: "1"
    date: "2"
    title: "The MIPS Assembly Language and Instructions"
    link: "Activities/liascript-mipsinstructions.md"
    liapage: true
    deliverables:
      - dtitle: "Participation: Pre-Assessment Due"
        dlink: "./Assignments/Participation/PreAssessment"
        points: 10
        rubricpath: "_pages/Assignments/Participation/participation-preassessment.md"
        submission_types: "written"
    readings:
      - rtitle: "COD Chapter 2.1-2.3"
        rlink: false
  - week: "1"
    date: "3"
    title: "The MIPS Assembly Language and Instructions"
    deliverables:
      - dtitle: "Programming Assignment: Number Conversions Handed Out"
        dlink: "./Assignments/Programming/NumberSystemConversion"
        points: 100
        rubricpath: "_pages/Assignments/assignment-numbersystemconversion.md"
      - dtitle: "Written Assignment: Binary Practice Problems Handed Out"
        dlink: "./Activities/NumberSystems"
        points: 10
        submission_types: "written"
  - week: "3"
    date: "0"
    title: "From MIPS to Machine Language"
    link: "Activities/liascript-machinelanguage.md"
    liapage: true
    deliverables:
      - dtitle: "Lab: Number Systems Due"
        dlink: "./Labs/NumberSystems"
        points: 100
        rubricpath: "_pages/Labs/lab-numbersystems.md"
      - dtitle: "Written Assignment: Binary Practice Problems Due"
        dlink: "./Activities/NumberSystems"
        points: 10
        submission_types: "written"
    readings:
      - rtitle: "COD Chapter 2.5-2.6"
        rlink: false
      - rtitle: "Eater: Hello World on a 6502"
        rlink: "https://www.youtube.com/watch?v=LnzuMJLZRdU&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=1"
  - week: "3"
    date: "1"
    title: "Lab: Introduction to MIPS Programming"
    deliverables:
      - dtitle: "Lab: Introduction to MIPS Programming Handed Out"
        dlink: "./Labs/MIPSIntro"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsintro.md"
      - dtitle: "Programming Assignment: Number Conversions First Draft Due"
        dlink: "./Assignments/Programming/NumberSystemConversion"
        points: 21
        rubricpath: "_pages/Assignments/assignment-numbersystemconversion.md"
        rubricsection: first_draft
  - week: "3"
    date: "2"
    title: "MIPS Conditionals"
    link: "Activities/liascript-mipsconditionals.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 2.7"
        rlink: false
  - week: "3"
    date: "3"
    title: "MIPS Conditionals"
    readings:
      - rtitle: "Eater: How CPUs Read Machine Code"
        rlink: "https://www.youtube.com/watch?v=yl8vPW5hydQ&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=2"
  - week: "4"
    date: "0"
    title: "Lab: Bitwise Logical Operators"
    deliverables:
      - dtitle: "Lab: Introduction to MIPS Programming Due"
        dlink: "./Labs/MIPSIntro"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsintro.md"
      - dtitle: "Lab: Bitwise Logical Operators Handed Out"
        dlink: "./Labs/BitwiseLogic"
        points: 100
        rubricpath: "_pages/Labs/lab-bitwiselogic.md"
  - week: "4"
    date: "1"
    title: "MIPS Iteration"
    link: "Activities/liascript-mipsiteration.md"
    liapage: true
    deliverables:
      - dtitle: "Programming Assignment: Number Conversions Due"
        dlink: "./Assignments/Programming/NumberSystemConversion"
        points: 100
        rubricpath: "_pages/Assignments/assignment-numbersystemconversion.md"
  - week: "4"
    date: "2"
    title: "MIPS Procedures"
    link: "Activities/liascript-mipsprocedures.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 2.8, 2.10"
        rlink: false
      - rtitle: "Eater: Assembly to Machine Code"
        rlink: "https://www.youtube.com/watch?v=oO8_2JJV0B4&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=3"
  - week: "4"
    date: "3"
    title: "MIPS Procedures"
    link: "Activities/liascript-mipsprocedures.md"
    liapage: true
    deliverables:
      - dtitle: "Programming Assignment: MIPS Programming Handed Out"
        dlink: "./Assignments/MIPSProgramming"
        points: 100
        rubricpath: "_pages/Assignments/assignment-mipsprogramming.md"    
  - week: "5"
    date: "0"
    title: "Lab: MIPS if Statements"
    deliverables:
      - dtitle: "Lab: Bitwise Logical Operators Due"
        dlink: "./Labs/BitwiseLogic"
        points: 100
        rubricpath: "_pages/Labs/lab-bitwiselogic.md"    
      - dtitle: "Lab: MIPS if Statements Handed Out"
        dlink: "./Labs/MIPSConditionals"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsconditionals.md"
  - week: "5"
    date: "1"
    title: "From MIPS to Machine Language: Branches and Jumps"
    link: "Activities/liascript-machinelanguage.md"
    liapage: true
    deliverables:
      - dtitle: "Written Assignment: Branch and Jump Practice Handed Out"
        dlink: "./Activities/MachineLanguage"
        points: 10
        submission_types: "written"
  - week: "5"
    date: "2"
    title: "The Stack"
    link: "Activities/liascript-stack.md"
    liapage: true
    deliverables:
      - dtitle: "Participation: Self-Assessment Handed Out"
        dlink: "./Assignments/Participation/SelfAssessment"
        points: 10
        rubricpath: "_pages/Assignments/Participation/participation-selfassessment.md"
        submission_types: "written"
  - week: "5"
    date: "3"
    title: "Data Structures"
    link: "Activities/liascript-datastructures.md"
    liapage: true
    deliverables:
      - dtitle: "Lab: MIPS if Statements Due"
        dlink: "./Labs/MIPSConditionals"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsconditionals.md"
      - dtitle: "Midterm: Midterm Exam Handed Out"
        dlink: false
        points: 100
        submission_types: "written"
      - dtitle: "Programming Assignment: MIPS Programming First Draft Due"
        dlink: "./Assignments/MIPSProgramming"
        points: 18
        rubricpath: "_pages/Assignments/assignment-mipsprogramming.md"
        rubricsection: first_draft
    readings:
      - rtitle: "Controlling an LCD Screen by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=FY3zTUaykVo&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=4"
  - week: "6"
    date: "0"
    title: "Lab: Implementing loops in MIPS Assembly"
    deliverables:
      - dtitle: "Lab: Implementing loops in MIPS Assembly Handed Out"
        dlink: "./Labs/MIPSIteration"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsiteration.md"
  - week: "6"
    date: "1"
    title: "Data Structures"
    deliverables:
      - dtitle: "Written Assignment: Branch and Jump Practice Due"
        dlink: "./Activities/MachineLanguage"
        points: 10
        submission_types: "written"
  - week: "6"
    date: "2"
    title: "Computer Arithmetic: Addition and Subtraction"
    link: "Activities/liascript-computerarithmeticaddsubtract.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 3.1-3.2"
        rlink: false
  - week: "6"
    date: "3"
    title: "Recursion in MIPS"
    link: "Activities/liascript-mipsrecursion.md"
    liapage: true
    deliverables:
      - dtitle: "Midterm: Midterm Exam Due"
        dlink: false
        points: 100
        submission_types: "written"
      - dtitle: "Programming Assignment: MIPS Programming Due"
        dlink: "./Assignments/MIPSProgramming"
        points: 100
        rubricpath: "_pages/Assignments/assignment-mipsprogramming.md"
  - week: "8"
    date: "0"
    title: "Computer Arithmetic: Addition and Subtraction"
    readings:
      - rtitle: "What is a Stack by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=xBjQVxVxOxc&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=5"
  - week: "8"
    date: "1"
    title: "Arithmetic: Add and Subtract Logic Gates"
    link: "Activities/liascript-computerarithmeticaddsubtractlogicgates.md"
    liapage: true
    readings:
      - rtitle: "How Computers Add Numbers by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=wvJc9CZcvBc"
      - rtitle: "Optional Digital Works: One Gate with Two Inputs"
        rlink: "./Activities/DigitalWorksLogicGate"
  - week: "8"
    date: "2"
    title: "Computer Arithmetic: Multiplication and Division"
    link: "Activities/liascript-computerarithmeticmultiplydivide.md"
    liapage: true
    deliverables:
      - dtitle: "Lab: Implementing loops in MIPS Assembly Due"
        dlink: "./Labs/MIPSIteration"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsiteration.md"
    readings:
      - rtitle: "COD Chapter 3.3-3.4"
        rlink: false
  - week: "8"
    date: "3"
    title: "Arithmetic: Multiply, Divide, Floating Point"
    link: "Activities/liascript-computerarithmeticfloatingpoint.md"
    liapage: true
    deliverables:
      - dtitle: "Participation: Self-Assessment Due"
        dlink: "./Assignments/Participation/SelfAssessment"
        points: 10
        rubricpath: "_pages/Assignments/Participation/participation-selfassessment.md"
        submission_types: "written"
    readings:
      - rtitle: "COD Chapter 3.5"
        rlink: false
      - rtitle: "Goldberg: Floating Point Arithmetic"
        rlink: "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html"
      - rtitle: "RAM and Bus Timing by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=i_wrxBdXTgM&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=6"
  - week: "10"
    date: "0"
    title: "Lab: Procedures and Recursion in MIPS"
    deliverables:
      - dtitle: "Lab: Procedures and Recursion in MIPS Handed Out"
        dlink: "./Labs/MIPSProceduresRecursion"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsproceduresrecursion.md"
  - week: "10"
    date: "1"
    title: "Computer Arithmetic: Floating Point"
    link: "Activities/liascript-computerarithmeticfloatingpoint.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 3.5"
        rlink: false
  - week: "10"
    date: "2"
    title: "Lab: Computer Arithmetic"
    deliverables:
      - dtitle: "Lab: Computer Arithmetic Handed Out"
        dlink: "./Labs/ComputerArithmetic"
        points: 100
        rubricpath: "_pages/Labs/lab-computerarithmetic.md"
  - week: "10"
    date: "3"
    title: "MIPS Processor Design: The ALU"
    link: "Activities/liascript-alu.md"
    liapage: true
    deliverables:
      - dtitle: "Lab: Procedures and Recursion in MIPS Due"
        dlink: "./Labs/MIPSProceduresRecursion"
        points: 100
        rubricpath: "_pages/Labs/lab-mipsproceduresrecursion.md"
    readings:
      - rtitle: "Subroutines by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=omI0MrTWiMU&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=7"
      - rtitle: "COD Chapter B.5"
        rlink: false
  - week: "11"
    date: "0"
    title: "MIPS Processor Design: The ALU"
  - week: "11"
    date: "1"
    title: "MIPS Processor Design: The ALU"
    deliverables:
      - dtitle: "Programming Assignment: Float Bit Fields Handed Out"
        dlink: "./Assignments/FloatingPoint"
        points: 100
        rubricpath: "_pages/Assignments/assignment-floatingpoint.md"
  - week: "11"
    date: "2"
    title: "MIPS Processor Design: The ALU"
    readings:
      - rtitle: "Optional Practice Lab: ALU Design"
        rlink: "./Labs/ALUDesign"
  - week: "11"
    date: "3"
    title: "The MIPS Single Cycle Design"
    link: "Activities/liascript-mipssinglecycle.md"
    liapage: true
    deliverables:
      - dtitle: "Lab: Computer Arithmetic Due"
        dlink: "./Labs/ComputerArithmetic"
        points: 100
        rubricpath: "_pages/Labs/lab-computerarithmetic.md"
    readings:
      - rtitle: "COD Chapter 4.1-4.4"
        rlink: false
      - rtitle: "Computers on a Breadboard by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=fCbAafKLqC8&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=8"
  - week: "12"
    date: "0"
    title: "Lab: Adder Design"
    deliverables:
      - dtitle: "Lab: Adder Design Handed Out"
        dlink: "./Labs/AdderDesign"
        points: 100
        rubricpath: "_pages/Labs/lab-adderdesign.md"
  - week: "12"
    date: "1"
    title: "The MIPS Single Cycle Design"
    deliverables:
      - dtitle: "Lab: Tracing the Single Cycle Datapath Handed Out"
        dlink: "./Labs/SingleCycle"
        points: 100
        rubricpath: "_pages/Labs/lab-singlecycle.md"
      - dtitle: "Programming Assignment: Float Bit Fields First Draft Due"
        dlink: "./Assignments/FloatingPoint"
        points: 18
        rubricpath: "_pages/Assignments/assignment-floatingpoint.md"
        rubricsection: first_draft
  - week: "12"
    date: "2"
    title: "The MIPS Single Cycle Design"
    deliverables:
      - dtitle: "Final Project: Project and Presentation Handed Out"
        dlink: "Projects/Final"
        points: 100
        rubricpath: "_pages/Projects/proj-final.md"    
  - week: "12"
    date: "3"
    title: "The MIPS Single Cycle Design"
    readings:
      - rtitle: "How Assembly Language Loops Work by Ben Eater"
        rlink: "https://www.youtube.com/watch?v=ZYJIakkcLYw&list=PLowKtXNTBypFbtuVMUVXNR0z1mu7dp7eH&index=9"
      - rtitle: "COD Chapter 4.5"
        rlink: false
  - week: "13"
    date: "0"
    title: "The MIPS Multicycle Datapath"
    link: "Activities/liascript-mipsmulticycle.md"
    liapage: true
    deliverables:
      - dtitle: "In-Class Assessment: The Single Cycle Datapath"
        dlink: "./Assignments/Participation/SingleCycleAssessment"
        points: 10
        rubricpath: "_pages/Assignments/Participation/participation-singlecycleassessment.md"
        submission_types: "written"
      - dtitle: "Assignment: Single Cycle Datapath Handed Out"
        dlink: "./Assignments/SingleCycle"
        points: 100
        rubricpath: "_pages/Assignments/assignment-singlecycle.md"
  - week: "13"
    date: "2"
    title: "Lab: 1 Bit ALU"
    deliverables:
      - dtitle: "Lab: Adder Design Due"
        dlink: "./Labs/AdderDesign"
        points: 100
        rubricpath: "_pages/Labs/lab-adderdesign.md"
      - dtitle: "Lab: 1 Bit ALU Handed Out"
        dlink: "./Labs/ALU1Bit"
        points: 100
        rubricpath: "_pages/Labs/lab-alu1bit.md"    
    readings:
      - rtitle: "COD Chapter 5.1-5.4"
        rlink: false
  - week: "13"
    date: "3"
    title: "Pipelining the MIPS Datapath"
    link: "Activities/liascript-mipspipeline.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 4.6-4.8"
        rlink: false
    deliverables:
      - dtitle: "Lab: Tracing the Single Cycle Datapath Due"
        dlink: "./Labs/SingleCycle"
        points: 100
        rubricpath: "_pages/Labs/lab-singlecycle.md"
      - dtitle: "Final Project: Project and Presentation First Draft Due"
        dlink: "Projects/Final"
        points: 18
        rubricpath: "_pages/Projects/proj-final.md"
        rubricsection: first_draft
      - dtitle: "Lab: 4 Bit ALU Handed Out"
        dlink: "./Labs/ALU4Bit"
        points: 100
        rubricpath: "_pages/Labs/lab-alu4bit.md"
  - week: "14"
    date: "0"
    title: "The Memory Hierarchy: Cache Design"
    link: "Activities/liascript-cache.md"
    liapage: true
    deliverables:
      - dtitle: "Programming Assignment: Float Bit Fields Due"
        dlink: "./Assignments/FloatingPoint"
        points: 100
        rubricpath: "_pages/Assignments/assignment-floatingpoint.md"
  - week: "14"
    date: "1"
    title: "The Memory Hierarchy: Cache Design"
    deliverables:
      - dtitle: "Assignment: Single Cycle Datapath First Draft Due"
        dlink: "./Assignments/SingleCycle"
        points: 18
        rubricpath: "_pages/Assignments/assignment-singlecycle.md"
        rubricsection: first_draft
  - week: "14"
    date: "2"
    title: "Lab: 4 Bit ALU"
    deliverables:
      - dtitle: "Lab: 1 Bit ALU Due"
        dlink: "./Labs/ALU1Bit"
        points: 100
        rubricpath: "_pages/Labs/lab-alu1bit.md"
  - week: "14"
    date: "3"
    title: "MIPS Pipeline Hazards"
    link: "Activities/liascript-mipspipelinehazards.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 4.9"
        rlink: false
    deliverables:
      - dtitle: "Lab: 4 Bit ALU Due"
        dlink: "./Labs/ALU4Bit"
        points: 100
        rubricpath: "_pages/Labs/lab-alu4bit.md"
  - week: "15"
    date: "0"
    title: "The Memory Hierarchy: Virtual Memory"
    link: "Activities/liascript-virtualmemory.md"
    liapage: true
    readings:
      - rtitle: "COD Chapter 5.7"
        rlink: false
    deliverables:
      - dtitle: "In-Class Assessment: Pipelining"
        dlink: "./Assignments/Participation/PipelineAssessment"
        points: 10
        rubricpath: "_pages/Assignments/Participation/participation-pipelineassessment.md"
        submission_types: "written"
      - dtitle: "Final Project: Project and Presentation Due"
        dlink: "Projects/Final"
        points: 100
        rubricpath: "_pages/Projects/proj-final.md"
  - week: "15"
    date: "1"
    title: "Review"
    deliverables:
      - dtitle: "Assignment: Single Cycle Datapath Due"
        dlink: "./Assignments/SingleCycle"
        points: 100
        rubricpath: "_pages/Assignments/assignment-singlecycle.md"          
          
university:
  semester: "Spring"
  academicyear: "2024-25"
  fall:
  - kname: "Add Deadline"
    kdate: "2024/09/06"
    kdisplay: true
  - kname: "Mid Semester Grades Posted"
    kdate: "2024/10/11"
    kdisplay: false
  - kname: "Drop with a W Deadline"
    kdate: "2024/11/19"
    kdisplay: true      
  - kname: "Reading Day"
    kdate: "2024/12/10"
    kdisplay: true
  - kname: "Finals Week Begins"
    kdate: "2024/12/11"
    kdisplay: false
  - kname: "Finals Week Ends"
    kdate: "2024/12/17"
    kdisplay: false
  spring:
  - kname: "Add Deadline"
    kdate: "2025/02/04"
    kdisplay: true
  - kname: "Mid Semester Grades Posted"
    kdate: "2025/03/07"
    kdisplay: false
  - kname: "Drop with a W Deadline"
    kdate: "2025/04/18"
    kdisplay: true    
  - kname: "CoSA"
    kdate: "2025/04/23"
    kdisplay: true   
  - kname: "Reading Day"
    kdate: "2025/05/08"
    kdisplay: false
  - kname: "Finals Week Begins"
    kdate: "2025/05/09"
    kdisplay: false
  - kname: "Finals Week Ends"
    kdate: "2025/05/15"
    kdisplay: false    
  - kname: "Baccalaureate"
    kdate: "2025/05/16"
    kdisplay: false
  - kname: "Commencement"
    kdate: "2025/05/17"
    kdisplay: false    
  fallholidays:
  - date: "2024/10/14"
  - date: "2024/10/15"
  - date: "2024/10/16"
  - date: "2024/11/27"
  - date: "2024/11/28"
  - date: "2024/11/29" 
  springholidays:
  - date: "2025/01/20"  
  - date: "2025/01/21"
  - date: "2025/03/10"  
  - date: "2025/03/11"
  - date: "2025/03/12" 
  - date: "2025/03/13"
  - date: "2025/03/14"  
  
---

## Homework

### Labs
Every week, we will have a lab session where students get a chance to practice concepts we just learned in a safe and [collaborative](#collaboration) environment. Tasks will be given that serve as warm-ups for the larger assignments, and final submissions will be graded on a scale from 0 to 2. Students will have a chance to refine their submissions until the Friday of every week, and there will be help from the Lab T.A.s listed above.

### Assignments
The bulk of the grade in the course will be earned by completing individual programming assignments. Be sure to start them early! Note that [collaboration and sharing rules](#collaboration) differ slightly for labs and assignments.

## Classroom Participation

### Group Work \[[^1]\]
In addition to ordinary participation that follows the natural rhythm of a lecture, most days there will be at least one followup problem, which is a question that follows on the heels of newly presented material. Students will split into groups of 2 and try to write some code to address a particular problem. When a group of students believe they have figured out the answer, they raise their hand. The other students can continue to work while I verify that the answer is correct. If the answer is correct, the students present the answer to the class. If the group is not correct upon my checking, then the groups continue this process until one gets it correct.

Other ways to help your fellow classmates in class are as follows:

- Helping to teach a student a topic during office hours.
- Certain calls for participation in class
- Particularly helpful or insightful messages on Microsoft Teams
- Finding mistakes in the book or on the assigned homework and labs

### Class Participation and Classroom Etiquette \[[^1]\]
For classroom attendance, the following rules apply:

- Please be attentive during class. There will be class exercises that involve coding, but class time should be used for learning computer science. It is imperative that technology be used for this purpose during our class time together. **Alternatively, please try to think of this as a safe space away from social media.** We could all use a break, and we are fortunate to have a good excuse to make that space.
- Please follow common courtesy. For instance, you can bring food and drink as long as it's not distracting, but please clean up after yourself if you do. Our janitorial staff deserves the utmost respect and help with their job.
- In-class exercises and "low stakes" activities will take place individually and in groups to assess our progress together.  These exercises will be given both synchronously (for example, in-class activities, pair programming exercises) and asynchronously (for example, pre-lab exercises, peer code reviews, book surveys) and will be graded on a participation basis.  These are given equal weight and form the basis of the class participation score.
- If a class session is remote, please feel free to make choices that make you most comfortable.  For example, I will record these sessions for students who cannot make the session or for those who would benefit from a review of the material.  I'd encourage you to enable your video feed if it is available, but if you need leave your video off, you feel free to do so; however, if you find that this becomes necessary on a prolonged basis, please see me to discuss.  Please keep your microphone on mute to avoid background noises while others are speaking; however, please do not feel "mic fright" about unmuting to speak up and participate anytime.  If, however, you would prefer to communicate via the chat interface (either exclusively or in combination with your audio/video), you should feel free to do that.  Whether in-person or remote, all I ask is that you engage as best you can; the material is challenging but fun, and we're all here to learn new things together.

[^1]: This introduction is adapted from Dr. Tralie's CS173 [Course Syllabus](http://www.ctralie.com/Teaching/CS173_S2020/index.html).
