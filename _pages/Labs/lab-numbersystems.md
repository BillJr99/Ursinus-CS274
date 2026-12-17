---
layout: assignment
permalink: /Labs/NumberSystems
title: "CS274: Computer Architecture - Number Systems"


info:
  coursenum: CS274
  points: 100
  goals:
    - To convert between decimal, hexadecimal, and binary number representations

  rubric:
    - weight: 14
      description: "Five decimal values generated and converted to binary and hexadecimal"
      preemerging: "Fewer than two decimal values are converted, or the decimal set was not done"
      beginning: "Two or three of five are correct, or only one target base is converted"
      progressing: "Four of five decimal values are converted correctly to both bases"
      proficient: "All five generated decimal values are converted correctly to binary and to hexadecimal, and the tool reports Correct for each"
    - weight: 14
      description: "Five binary values generated and converted to decimal and hexadecimal"
      preemerging: "Fewer than two binary values are converted, or the binary set was not done"
      beginning: "Two or three of five are correct, or only one target base is converted"
      progressing: "Four of five binary values are converted correctly to both bases"
      proficient: "All five generated binary values are converted correctly to decimal and to hexadecimal, and the tool reports Correct for each"
    - weight: 14
      description: "Five hexadecimal values generated and converted to decimal and binary"
      preemerging: "Fewer than two hexadecimal values are converted, or the hexadecimal set was not done"
      beginning: "Two or three of five are correct, or only one target base is converted"
      progressing: "Four of five hexadecimal values are converted correctly to both bases"
      proficient: "All five generated hexadecimal values are converted correctly to decimal and to binary, and the tool reports Correct for each"
    - weight: 10
      description: "Console log copied into the class notebook"
      preemerging: "No console log is in the notebook, or it is a screenshot too small to read"
      beginning: "The log is in the notebook but covers only some of the three sets, or only shows final answers"
      progressing: "The log is in the notebook but a few entries are missing or cut off"
      proficient: "The developer console log for all 15 conversions is pasted into the class notebook, and every entry shows the value and the Correct or Incorrect check"
    - weight: 8
      description: "Incorrect checks revisited"
      preemerging: "Incorrect entries were deleted or ignored, or the log shows no checks"
      beginning: "Incorrect entries are noted but not corrected"
      progressing: "Most Incorrect entries were revisited, with one left unresolved"
      proficient: "Every entry the tool marked Incorrect has a later corrected attempt that is marked Correct, or the notebook explains the slip"
    - weight: 14
      description: "Written approach for each pair of number systems"
      preemerging: "The answer is missing, or describes only one pair"
      beginning: "The answer covers two or three pairs, or only restates the tool's behavior"
      progressing: "The answer covers four or five of the six pairs, or covers all six without saying how you would do it in code"
      proficient: "The answer describes your approach for all six pairs (decimal to binary, binary to decimal, decimal to hex, hex to decimal, binary to hex, hex to binary) in a way that could be turned into a program"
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
      proficient: "Submitted as the Canvas submission, with the console log pasted into your class notebook, using a notebook page and the Canvas entry the lab names; every link and attachment opens without asking for permission"
    - weight: 6
      description: "Documentation"
      preemerging: "No readme, report, or comments, or they are unrelated to the work submitted"
      beginning: "Documentation is thin: the log labels and the written approach mostly restate the code or the task, and a reader would have to guess how to build and run the work"
      progressing: "Documentation covers most of what the assignment asks (the log labels and the written approach), but one expected item is missing or a step needed to build and run the work is left out"
      proficient: "The log is labeled by set (decimal, binary, hexadecimal), and the written approach explains each conversion step in your own words; a reader can build and run (or reproduce) your work from this documentation alone"
    - weight: 4
      description: "All required files included"
      preemerging: "Most required items are missing; only part of the work was submitted"
      beginning: "Two required items are missing, empty, or will not open"
      progressing: "One required item is missing, empty, or will not open"
      proficient: "Every required item is present, opens, and is the final version: the console log for all 15 conversions and your written answer about your approach"
    - weight: 3
      description: "Nothing extraneous"
      preemerging: "The submission is mostly clutter (compiled output, IDE folders, large data, many old copies), or it includes secrets or credentials"
      beginning: "Several stray items are included, or an old or duplicate copy of the work makes it unclear which version to grade"
      progressing: "One or two stray items are included (for example, one build artifact, an editor file, or an old copy)"
      proficient: "The submission contains only what was asked for: no unrelated screenshots, duplicate logs, or notes from other classes, and no secrets, passwords, or personal data"
    - weight: 3
      description: "Organization"
      preemerging: "No discernible organization: everything is in one place or one block, so the grader cannot tell what is what"
      beginning: "The layout is hard to follow: related items are scattered, items are out of order, or formatting varies throughout"
      progressing: "The layout is mostly clear, but one part is hard to find or the formatting is inconsistent in a few places"
      proficient: "The log is grouped as decimal, binary, then hexadecimal with each generated value beside its conversion, and the written approach sits in its own labeled section"
    - weight: 3
      description: "Naming"
      preemerging: "Names ignore what the assignment specifies and follow no consistent convention, so files cannot be told apart by name"
      beginning: "Several names ignore what the assignment specifies, or the convention changes from file to file, or names are vague (x, temp, file1, final2)"
      progressing: "Names follow the assignment and a consistent convention, with a few exceptions (for example, one file or a few variables with throwaway names)"
      proficient: "Files follow the names the assignment specifies; where it specifies none, names follow a reasonable convention of your choosing, applied consistently"

  readings:
    - rlink: ../Activities/NumberSystems
      rtitle: Number Systems Activity

  questions:
    - "In your own words, describe the approach you took to converting between each of the pairs of number systems.  Imagine that you were to do this programmatically; how would you do it?"

tags:
  - numbers

---

Using the tool below, generate 5 decimal, 5 binary, and 5 hexadecimal values, and convert them.  In your browser, open your developer tools console and copy the log output into your class notebook.

<script language="JavaScript">
function gen2() {
    var val = Math.floor(Math.random() * 2048) + 1
    
    document.getElementById("decimal").value = "";
    document.getElementById("binary").value = val.toString(2);
    document.getElementById("hexadecimal").value = "";
}

function gen10() {
    var val = Math.floor(Math.random() * 2048) + 1
    
    document.getElementById("decimal").value = val.toString();
    document.getElementById("binary").value = "";
    document.getElementById("hexadecimal").value = "";
}

function gen16() {
    var val = Math.floor(Math.random() * 2048) + 1
    
    document.getElementById("decimal").value = "";
    document.getElementById("binary").value = "";
    document.getElementById("hexadecimal").value = val.toString(16);
}

function check() {
    var bin = document.getElementById("binary").value;
    bin = parseInt(bin, 2);
    var hex = document.getElementById("hexadecimal").value;
    hex = parseInt(hex, 16);
    var dec = document.getElementById("decimal").value;
    dec = parseInt(dec, 10);
    
    console.log("Decimal: " + document.getElementById("decimal").value + " Binary: " + document.getElementById("binary").value + " Hexadecimal: " + document.getElementById("hexadecimal").value);
    console.log("Decimal: " + dec.toString() + " Binary: " + bin.toString() + " Hexadecimal: " + hex.toString());
    
    if(hex == bin && dec == bin) {
        alert("Correct!");
        console.log("Correct");
    } else {
        alert("Not quite!");
        console.log("Incorrect");
    }
  
    document.getElementById("responses").innerHTML += "Decimal: " + document.getElementById("decimal").value + " Binary: " + document.getElementById("binary").value + " Hexadecimal: " + document.getElementById("hexadecimal").value + "\n";
    document.getElementById("responses").innerHTML += "Decimal: " + dec.toString() + " Binary: " + bin.toString() + " Hexadecimal: " + hex.toString() + "\n";
    
    if(hex == bin && dec == bin) {
        document.getElementById("responses").innerHTML += "Correct\n";
    } else {
        document.getElementById("responses").innerHTML += "Incorrect\n";
    }  
}
</script>

<div align="center">
<div align="left">
Decimal Value: <input id="decimal" name="decimal" /><br>
Binary Value: <input id="binary" name="binary" /><br>
Hexadecimal Value: <input id="hexadecimal" name="hexadecimal" /><br>
<br>
<button id="bgen10" onclick="gen10()">Generate Decimal</button><br>
<button id="bgen2" onclick="gen2()">Generate Binary</button><br>
<button id="bgen16" onclick="gen16()">Generate Hexadecimal</button><br>
<br>
<button id="bcheck" onclick="check()">Check</button>
<br>
<br>
<h3>Output Log</h3>
<textarea rows="5" cols="50" id="responses"></textarea>
</div>
</div>

## What to Turn In

- **Files:** the console log for all 15 conversions (5 decimal, 5 binary, and 5 hexadecimal), grouped by set, and your written answer describing your approach to converting between each pair of number systems.
- **Where and format:** Paste the console log into a page of your class notebook, as the lab asks, and submit the Canvas entry for this lab with your written answer.
- **Naming:** Name your files clearly and use the same convention throughout. The page does not specify file names.
- **Leave out:** unrelated screenshots, duplicate logs, and notes from other classes, and no secrets, passwords, or personal data.
